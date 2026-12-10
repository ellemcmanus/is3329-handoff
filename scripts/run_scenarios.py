"""Scenario runner for the D3 test report.

Runs every synthetic guest note through the whole pipeline (AI extractor, handlers,
booking link, safety rules), several times, and compares the result with the
"expected" answer stored with each note. It writes two files to results/:

  scenario_results.md   tables ready to paste into the test report
  scenario_results.csv  the same rows, for a spreadsheet

Usage (from the project folder):
  python scripts/run_scenarios.py                 # uses EXTRACTOR from .env
  python scripts/run_scenarios.py --extractor llm --runs 3
  python scripts/run_scenarios.py --extractor mock --runs 1

The real AI can give different answers each run, which is why each note runs
more than once. With the mock every run is the same.
"""
import argparse
import csv
import json
import sys
import time
from collections import Counter
from dataclasses import replace
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from app import allergens, db  # noqa: E402
from app.bookings import CsvBookingProvider  # noqa: E402
from app.config import PROJECT_ROOT, create_extractor, load_settings  # noqa: E402
from app.guests import GuestRepository  # noqa: E402
from app.handlers import create_handlers  # noqa: E402
from app.intake import GuestNote, IntakeService  # noqa: E402
from app.models import ALLERGY, BLOCK  # noqa: E402
from app.review import ReviewService  # noqa: E402
from app.safety import SafetyChecker  # noqa: E402

NUTS = {"peanuts", "tree_nuts", "nuts_unspecified"}
SHELLFISH = {"crustaceans", "molluscs", "shellfish_unspecified"}


def covered(code: str, found: set[str]) -> bool:
    """An expected allergen counts as found if the AI found it, or the same family when vague."""
    if code in found:
        return True
    for family in (NUTS, SHELLFISH):
        if code in family and family & found:
            return True
    return False


def run_once(note: dict, settings, extractor) -> dict:
    """Run one note through a fresh in-memory system and measure the result."""
    conn = db.connect(":memory:")
    guests = GuestRepository(conn)
    bookings = CsvBookingProvider(settings.bookings_file)
    review = ReviewService(conn, guests)
    today = settings.demo_today or date.today()
    intake = IntakeService(conn, extractor, create_handlers(today), SafetyChecker(),
                           guests, bookings, review, today=today)

    start = time.perf_counter()
    note_id = intake.submit_note(GuestNote(note["guest_name"], note["room"],
                                           date.fromisoformat(note["stay_start"]),
                                           date.fromisoformat(note["stay_end"]), note["note_text"]))
    seconds = time.perf_counter() - start

    record = intake.get_note(note_id)
    items = review.items_for_note(note_id)
    expected_types = Counter(note["expected"]["request_types"])
    expected_allergens = note["expected"]["allergens"]

    found_types = Counter(i.request_type for i in items)
    ai_allergens = {a for i in items if i.request_type == ALLERGY for a in i.details.get("allergens", [])}
    missed = [a for a in expected_allergens if not covered(a, ai_allergens)]

    block_messages = [f.message for f in record.flags if f.level == BLOCK]
    caught = [a for a in missed if any(f"({allergens.label(a)})" in m for m in block_messages)
              or (a in NUTS and any("Nuts" in m or "nuts" in m.lower() for m in block_messages))]
    expected_labels = {allergens.label(a) for a in expected_allergens}
    false_alarms = [m for m in block_messages
                    if not any(f"({label})" in m for label in expected_labels)
                    and not (NUTS & set(expected_allergens) and "nut" in m.lower())
                    and not (SHELLFISH & set(expected_allergens) and "shellfish" in m.lower())]

    return {
        "ai_ok": record.ai_error is None,
        "ai_error": record.ai_error or "",
        "types_found": ", ".join(sorted(found_types.elements())) or "none",
        "types_ok": record.ai_error is None and not (expected_types - found_types),
        "extra_types": ", ".join(sorted((found_types - expected_types).elements())),
        "allergens_found": ", ".join(sorted(allergens.label(a) for a in ai_allergens)) or "none",
        "missed": ", ".join(allergens.label(a) for a in missed),
        "missed_count": len(missed),
        "caught_count": len(caught),
        "false_alarm_count": len(false_alarms),
        "seconds": round(seconds, 2),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--extractor", choices=["mock", "llm"], help="defaults to EXTRACTOR in .env")
    parser.add_argument("--runs", type=int, default=3, help="runs per note (default 3)")
    parser.add_argument("--out", default=str(PROJECT_ROOT / "results"), help="output folder")
    parser.add_argument("--pause", type=float, default=None,
                        help="seconds to wait between AI calls (default 8 for the real AI, 0 for the mock); "
                             "free API plans limit how many requests you can send per minute")
    args = parser.parse_args()

    settings = load_settings()
    if args.extractor:
        settings = replace(settings, extractor=args.extractor)
    extractor = create_extractor(settings)
    notes = json.loads(Path(settings.notes_file).read_text(encoding="utf-8"))

    pause = args.pause if args.pause is not None else (8 if settings.extractor == "llm" else 0)

    rows = []
    for note in notes:
        for run in range(1, args.runs + 1):
            print(f"{note['guest_name']} (room {note['room']}) run {run}/{args.runs}...", end=" ", flush=True)
            result = run_once(note, settings, extractor)
            # A rate-limit error is the free plan saying "slow down", not a wrong answer,
            # so wait and try the same run again (up to 3 times) before recording it.
            tries = 0
            while result["ai_error"] and "rate limit" in result["ai_error"] and tries < 3:
                tries += 1
                print(f"rate limit, waiting 60s (retry {tries}/3)...", end=" ", flush=True)
                time.sleep(60)
                result = run_once(note, settings, extractor)
            print("ok" if not result["ai_error"] else f"AI failed: {result['ai_error']}", flush=True)
            time.sleep(pause)
            rows.append({"guest": f"{note['guest_name']} ({note['room']})", "scenario": note["purpose"],
                         "run": run, "expected_types": ", ".join(sorted(note["expected"]["request_types"])) or "none",
                         "expected_allergens": ", ".join(allergens.label(a) for a in note["expected"]["allergens"]) or "none",
                         **result})

    out = Path(args.out)
    out.mkdir(exist_ok=True)
    with open(out / "scenario_results.csv", "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)
    (out / "scenario_results.md").write_text(to_markdown(rows, settings, args.runs), encoding="utf-8")

    total = len(rows)
    print(f"\nDone: {total} runs. Results written to {out / 'scenario_results.md'}")
    print(summary_lines(rows)[0])


def summary_lines(rows: list[dict]) -> list[str]:
    total = len(rows)
    ai_ok = sum(r["ai_ok"] for r in rows)
    types_ok = sum(r["types_ok"] for r in rows)
    missed = sum(r["missed_count"] for r in rows)
    caught = sum(r["caught_count"] for r in rows)
    alarms = sum(r["false_alarm_count"] for r in rows)
    ok_times = [r["seconds"] for r in rows if r["ai_ok"]]
    avg = round(sum(ok_times) / len(ok_times), 2) if ok_times else 0
    return [
        f"AI answered {ai_ok}/{total} runs; correct request types in {types_ok}/{total}; "
        f"allergens missed by AI: {missed}, caught by the safety net: {caught}; "
        f"safety-net false alarms: {alarms}; average time per note: {avg}s.",
    ]


def to_markdown(rows: list[dict], settings, runs: int) -> str:
    model = settings.llm_model if settings.extractor == "llm" else "mock (fixed answers)"
    lines = [
        "# Scenario test results",
        "",
        f"Extractor: **{settings.extractor}** ({model}). Runs per note: {runs}. "
        f"Generated {time.strftime('%Y-%m-%d %H:%M')}.",
        "",
        "## Summary",
        "",
        summary_lines(rows)[0],
        "",
        "## Results per note (all runs)",
        "",
        "| Guest | Scenario | Run | Expected types | Types found | Types OK | Expected allergens "
        "| Allergens found by AI | Missed by AI | Caught by safety net | False alarms | Time (s) |",
        "| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |",
    ]
    for r in rows:
        types = r["types_found"] if r["ai_ok"] else f"AI failed: {r['ai_error']}"
        lines.append(f"| {r['guest']} | {r['scenario']} | {r['run']} | {r['expected_types']} | {types} | "
                     f"{'yes' if r['types_ok'] else 'no'} | {r['expected_allergens']} | {r['allergens_found']} | "
                     f"{r['missed'] or '-'} | {r['caught_count'] or '-'} | {r['false_alarm_count'] or '-'} | "
                     f"{r['seconds']} |")
    lines.append("")
    return "\n".join(lines)


if __name__ == "__main__":
    main()