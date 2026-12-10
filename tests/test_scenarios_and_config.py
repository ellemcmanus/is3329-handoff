"""Tests for the scenario runner (used for the test report) and for choosing the extractor."""
import json
import sys
from dataclasses import replace
from datetime import date
from pathlib import Path

from app.config import DATA_DIR, Settings, create_extractor
from app.extractor.llm import LLMExtractor
from app.extractor.mock import MockExtractor

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
from run_scenarios import run_once  # noqa: E402

NOTES = {n["guest_name"] + n["room"]: n for n in json.loads((DATA_DIR / "synthetic_notes.json").read_text())}
SETTINGS = Settings(database=":memory:", demo_today=date(2026, 12, 2))


def test_settings_choose_mock_or_real_extractor():
    assert isinstance(create_extractor(SETTINGS), MockExtractor)
    llm = replace(SETTINGS, extractor="llm", llm_base_url="https://example.test/v1", llm_model="m")
    assert isinstance(create_extractor(llm), LLMExtractor)


def test_scenario_runner_counts_a_missed_allergen_caught_by_the_safety_net():
    result = run_once(NOTES["Byrne4"], SETTINGS, create_extractor(SETTINGS))
    assert result["missed_count"] == 1 and result["caught_count"] == 1
    assert result["types_ok"] is False


def test_scenario_runner_records_ai_failure():
    result = run_once(NOTES["Fitzgerald15"], SETTINGS, create_extractor(SETTINGS))
    assert result["ai_ok"] is False and "Simulated AI failure" in result["ai_error"]


def test_scenario_runner_passes_a_correct_note():
    result = run_once(NOTES["Murphy3"], SETTINGS, create_extractor(SETTINGS))
    assert result["types_ok"] and result["missed_count"] == 0 and result["false_alarm_count"] == 0
