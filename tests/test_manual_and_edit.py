"""Tests for the D3 review features: adding a request by hand, editing and removing.
After each change the safety rules run again, so these check the flags update correctly."""
import pytest
from conftest import make_note

from app.models import BLOCK
from app.review import ConfirmationError

BYRNE = "Birthday on Thursday, could we have a small cake at dinner? No walnuts in it please."
FAILURE = "Simulate AI failure. Guest is allergic to prawns."


def test_ai_failure_then_manual_allergy_clears_the_safety_block(system):
    note_id = system.intake.submit_note(make_note("Fitzgerald", "15", FAILURE))
    assert any(f.level == BLOCK for f in system.intake.get_note(note_id).flags)

    system.intake.add_request(note_id, "allergy", {"person": "guest", "allergens": ["crustaceans"]})

    note = system.intake.get_note(note_id)
    item = system.review.items_for_note(note_id)[0]
    assert not any(f.level == BLOCK for f in note.flags)
    assert not item.is_blocked
    assert any("Entered by reception" in f.message for f in item.flags)


def test_adding_the_missed_allergen_unblocks_the_cake_and_carries_over(system):
    note_id = system.intake.submit_note(make_note("Byrne", "4", BYRNE))
    cake = system.review.items_for_note(note_id)[0]
    assert cake.is_blocked

    system.intake.add_request(note_id, "allergy", {"person": "Mrs Byrne", "allergens": ["tree_nuts"]})

    cake = system.review.get_item(cake.item_id)
    assert not cake.is_blocked
    assert any("Guest allergy applies: Tree nuts" in f.message for f in cake.flags)


def test_editing_a_date_outside_the_stay_is_flagged(system):
    note_id = system.intake.submit_note(make_note("Byrne", "4", BYRNE))
    cake = system.review.items_for_note(note_id)[0]
    system.intake.edit_request(cake.item_id, {"occasion": "birthday", "date": "2026-12-09", "request": "cake"})
    cake = system.review.get_item(cake.item_id)
    assert cake.details["edited"] is True
    assert any("outside the guest's stay" in f.message for f in cake.flags)


def test_confirmed_request_cannot_be_edited_or_removed(system):
    note_id = system.intake.submit_note(make_note("Kelly", "12", "Ms Kelly is allergic to nuts."))
    item = system.review.items_for_note(note_id)[0]
    system.review.confirm(item.item_id, "Aoife (reception)")
    with pytest.raises(ConfirmationError):
        system.intake.edit_request(item.item_id, {"allergens": ["peanuts"]})
    with pytest.raises(ConfirmationError):
        system.intake.remove_request(item.item_id)


def test_removing_a_wrong_request_keeps_the_others(system):
    murphy = ("Anniversary is Friday, husband is coeliac, can we have a picnic midday on Thursday? "
              "Also the beef was tough last time we dined.")
    note_id = system.intake.submit_note(make_note("Murphy", "3", murphy))
    complaint = [i for i in system.review.items_for_note(note_id) if i.request_type == "complaint"][0]
    system.intake.remove_request(complaint.item_id)
    assert sorted(i.request_type for i in system.review.items_for_note(note_id)) == [
        "allergy", "celebration", "picnic"]
