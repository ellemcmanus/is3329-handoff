"""Intake gateway: receives a guest note and passes it through the pipeline.

Target design: the note becomes a NoteReceived event on an event bus, and
each step below is a separate consumer working in the background.
Prototype (Simplified): the steps are direct function calls, one after the
other. Each step still goes through its component's interface, so moving
to an event bus later changes this file only.

D3 additions: reception can add a request by hand (when the AI fails or misses
something), edit a request before confirming it, or remove one the AI got wrong.
After any of these, refresh_note() re-runs the handlers, the booking link and the
safety rules for the whole note, so the flags are always up to date.
"""
import json
import sqlite3
from dataclasses import asdict, dataclass
from datetime import date, datetime

from app.bookings import BookingProvider
from app.extractor import ExtractorError, RequestExtractor
from app.guests import GuestRepository
from app.handlers.base import RequestHandler
from app.models import (BLOCK, CELEBRATION, INFO, WARNING, ExtractedRequest, Flag, Guest, HandoffItem,
                        NoteContext, parse_date)
from app.review import ReviewService
from app.safety import SafetyChecker


@dataclass
class GuestNote:
    guest_name: str
    room: str
    stay_start: date
    stay_end: date
    text: str


@dataclass
class NoteRecord:
    note_id: int
    guest: Guest
    text: str
    created_at: str
    ai_failed: bool
    flags: list[Flag]
    ai_error: str | None = None


class IntakeService:
    def __init__(self, conn: sqlite3.Connection, extractor: RequestExtractor,
                 handlers: dict[str, RequestHandler], safety: SafetyChecker,
                 guests: GuestRepository, bookings: BookingProvider, review: ReviewService,
                 today: date | None = None):
        self.conn = conn
        self.extractor = extractor
        self.handlers = handlers
        self.safety = safety
        self.guests = guests
        self.bookings = bookings
        self.review = review
        self.today = today or date.today()

    def submit_note(self, note: GuestNote) -> int:
        """Save the note, process it, and return its id for the review screen."""
        guest = self._find_or_create_guest(note)
        context = NoteContext(guest.name, guest.room, guest.stay_start, guest.stay_end, self.today)

        # 1. AI extraction (the slow step that can fail).
        ai_error = None
        try:
            extracted = self.extractor.extract(note.text, context)
        except ExtractorError as e:
            extracted, ai_error = [], str(e)

        # 2. Save the note and the raw requests, then work out every flag.
        note_id = self._save_note(guest, note.text, ai_error)
        self.review.save_pending(note_id, guest.guest_id,
                                 [HandoffItem(r.request_type, r.details, r.source_text) for r in extracted])
        self.refresh_note(note_id)
        return note_id

    def add_request(self, note_id: int, request_type: str, details: dict) -> int:
        """Reception adds a request by hand (AI unavailable, or the AI missed it)."""
        note = self._require_note(note_id)
        if request_type not in self.handlers:
            raise ValueError(f"Unknown request type: {request_type}")
        details = dict(details) | {"source": "manual"}
        item = HandoffItem(request_type, details, "Entered by reception")
        self.review.save_pending(note_id, note.guest.guest_id, [item])
        self.refresh_note(note_id)
        return item.item_id

    def edit_request(self, item_id: int, details: dict) -> None:
        """Reception corrects a request before confirming it."""
        item = self.review.get_item(item_id)
        if item is None:
            raise ValueError("Request not found.")
        details = dict(details) | {"source": item.details.get("source", "ai"), "edited": True}
        self.review.update_item(item_id, details, item.flags)
        self.refresh_note(item.note_id)

    def remove_request(self, item_id: int) -> int:
        """Reception removes a request the AI got wrong. Returns the note id."""
        item = self.review.get_item(item_id)
        if item is None:
            raise ValueError("Request not found.")
        self.review.remove(item_id)
        self.refresh_note(item.note_id)
        return item.note_id

    def refresh_note(self, note_id: int) -> None:
        """Re-run handlers, booking link and safety rules for every unconfirmed request."""
        note = self._require_note(note_id)
        guest = self.guests.get(note.guest.guest_id)
        items = self.review.items_for_note(note_id)

        # Validate each unconfirmed request again with the handler for its type.
        checked: list[HandoffItem] = []
        for item in items:
            if item.is_confirmed:
                checked.append(item)
                continue
            details = {k: v for k, v in item.details.items() if k != "booking"}
            fresh = self.handlers[item.request_type].validate(
                ExtractedRequest(item.request_type, details, item.source_text), guest)
            fresh.item_id, fresh.note_id = item.item_id, item.note_id
            if fresh.request_type == CELEBRATION:
                fresh.flags += self._link_booking(fresh, guest)
            if fresh.details.get("source") == "manual":
                fresh.flags.insert(0, Flag(INFO, "Entered by reception, not suggested by the AI."))
            checked.append(fresh)

        # Safety rules on the raw note and all the requests (runs even if the AI failed).
        note_flags: list[Flag] = []
        if note.ai_error:
            note_flags.append(Flag(WARNING, f"AI unavailable: {note.ai_error.rstrip('.')}. Add the requests below by hand."))
        elif not items:
            note_flags.append(Flag(INFO, "No kitchen requests found in this note. "
                                         "If that's wrong, add them below."))
        for flag in self.safety.check(note.text, checked, guest):
            if flag.item_index is None:
                note_flags.append(flag)
            elif not checked[flag.item_index].is_confirmed:
                checked[flag.item_index].flags.append(flag)

        # A note-level block (e.g. a missed allergen) blocks every unconfirmed request.
        blocks = [Flag(f.level, f.message) for f in note_flags if f.level == BLOCK]
        for item in checked:
            if not item.is_confirmed:
                item.flags += blocks
                self.review.update_item(item.item_id, item.details, item.flags)
        self._save_note_flags(note_id, note_flags)

    def get_note(self, note_id: int) -> NoteRecord | None:
        row = self.conn.execute("SELECT * FROM notes WHERE id = ?", (note_id,)).fetchone()
        if row is None:
            return None
        return NoteRecord(note_id=row["id"], guest=self.guests.get(row["guest_id"]),
                          text=row["note_text"], created_at=row["created_at"],
                          ai_failed=bool(row["ai_failed"]),
                          flags=[Flag(**f) for f in json.loads(row["flags"])],
                          ai_error=row["ai_error"])

    # Steps ---------------------------------------------------------------

    def _require_note(self, note_id: int) -> NoteRecord:
        note = self.get_note(note_id)
        if note is None:
            raise ValueError("Note not found.")
        return note

    def _find_or_create_guest(self, note: GuestNote) -> Guest:
        guest = self.guests.find(note.guest_name, note.room)
        if guest is None:
            guest = Guest(note.guest_name.strip(), str(note.room).strip(), note.stay_start, note.stay_end)
        else:
            guest.stay_start, guest.stay_end = note.stay_start, note.stay_end
        return self.guests.save(guest)

    def _link_booking(self, item: HandoffItem, guest: Guest) -> list[Flag]:
        day = parse_date(item.details.get("date"))
        if day is None:
            return []
        bookings = self.bookings.get_bookings(guest, day)
        service = item.details.get("service")
        if service:
            bookings = [b for b in bookings if b.service == service]
        if not bookings:
            return [Flag(WARNING, f"No restaurant booking found for {guest.name} on {day:%a %d %b}.")]
        if len(bookings) > 1:
            options = ", ".join(f"{b.service} {b.time}" for b in bookings)
            return [Flag(WARNING, f"{guest.name} has {len(bookings)} bookings that day ({options}). "
                                  f"Confirm which meal.")]
        b = bookings[0]
        item.details["booking"] = f"{b.day:%a %d %b}, {b.service} {b.time}, table {b.table}"
        return []

    def _save_note(self, guest: Guest, text: str, ai_error: str | None) -> int:
        cur = self.conn.execute(
            "INSERT INTO notes (guest_id, note_text, created_at, ai_failed, ai_error, flags) "
            "VALUES (?, ?, ?, ?, ?, '[]')",
            (guest.guest_id, text, datetime.now().isoformat(timespec="minutes"),
             int(ai_error is not None), ai_error))
        self.conn.commit()
        return cur.lastrowid

    def _save_note_flags(self, note_id: int, flags: list[Flag]) -> None:
        self.conn.execute("UPDATE notes SET flags = ? WHERE id = ?",
                          (json.dumps([asdict(f) for f in flags]), note_id))
        self.conn.commit()
