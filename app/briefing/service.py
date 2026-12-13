"""Briefing service: the written kitchen briefing that replaces the verbal hand-off.

One row per restaurant booking for a service, ordered by seating time, with
the guest's allergies first and their confirmed requests beside them.
Only CONFIRMED requests appear.
"""
from datetime import date

from app import allergens
from app.bookings import BookingProvider
from app.guests import GuestRepository
from app.models import (ALLERGY, CELEBRATION, COMPLAINT, PICNIC, URGENT, Briefing, BriefingRow,
                        HandoffItem, parse_date)
from app.review import ReviewService


class BriefingService:
    def __init__(self, bookings: BookingProvider, guests: GuestRepository, review: ReviewService):
        self.bookings = bookings
        self.guests = guests
        self.review = review

    def build(self, day: date, service: str) -> Briefing:
        rows = []
        for booking in self.bookings.get_service(day, service):  # already ordered by time
            guest = self.guests.find(booking.guest_name, booking.room)
            if guest is None:
                rows.append(BriefingRow(booking, [], []))
                continue
            confirmed = self.review.confirmed_for_guest(guest.guest_id)
            allergy_lines = self._allergy_lines(confirmed, guest.allergies)
            requests = self._without_repeats([i for i in confirmed if self._belongs_to_meal(i, day, service)])
            urgent = any(f.level == URGENT for i in requests for f in i.flags)
            rows.append(BriefingRow(booking, allergy_lines, requests, urgent))

        picnics = self._without_repeats([i for i in self.review.confirmed_of_type(PICNIC)
                                         if parse_date(i.details.get("date")) == day])
        return Briefing(day, service, rows, picnics)

    @staticmethod
    def _allergy_lines(confirmed: list[HandoffItem], profile_codes: list[str]) -> list[str]:
        lines, shown = [], set()
        for item in confirmed:
            if item.request_type != ALLERGY:
                continue
            codes = item.details.get("allergens", [])
            shown.update(codes)
            text = ", ".join(allergens.label(c) for c in codes) or item.details.get("avoid", "")
            extras = [x for x in (item.details.get("person"), item.details.get("severity")) if x]
            if item.details.get("kind") == "preference":
                extras.append("preference")
            line = text + (f" ({', '.join(extras)})" if extras else "")
            if line not in lines:  # the same allergy confirmed from two notes is shown once
                lines.append(line)
        # Allergies already on the guest's profile from an earlier note.
        for code in profile_codes:
            if code not in shown:
                lines.append(allergens.label(code))
        return lines

    @staticmethod
    def _without_repeats(items: list[HandoffItem]) -> list[HandoffItem]:
        """Keep one of each request: the same note analysed and confirmed twice
        (or the guest asking twice) should not put two cakes on the briefing."""
        kept, seen = [], set()
        for item in items:
            key = (item.request_type, tuple(sorted((k, str(v)) for k, v in item.details.items()
                                                   if k not in ("booking", "source", "edited"))))
            if key not in seen:
                seen.add(key)
                kept.append(item)
        return kept

    @staticmethod
    def _belongs_to_meal(item: HandoffItem, day: date, service: str) -> bool:
        if item.request_type == COMPLAINT:
            return True  # the kitchen should know before the guest's next meal
        if item.request_type == CELEBRATION:
            item_day = parse_date(item.details.get("date"))
            # The AI only fills "service" when the guest said lunch or dinner, and may send
            # it as null, so a celebration with no service shows at dinner (the usual case).
            item_service = (item.details.get("service") or "dinner").strip().lower()
            return item_day == day and item_service == service
        return False