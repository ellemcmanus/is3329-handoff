"""Tests for the real LLM extractor. A fake 'transport' replaces the network,
so these tests never call a real AI service, cost nothing and always give the same result.
They cover good replies, poor-quality replies and failures (D3 brief: AI failure tested)."""
import json
import socket
import urllib.error
from datetime import date

import pytest

from app.extractor import ExtractorError, RequestExtractor
from app.extractor.llm import LLMExtractor, anonymise, parse_reply
from app.models import NoteContext

CONTEXT = NoteContext("Murphy", "3", date(2026, 12, 2), date(2026, 12, 5), date(2026, 12, 2))
NOTE = "Mrs Murphy in Rm 3 is coeliac. Anniversary Friday, could we have a cake?"


def reply_with(content):
    """A fake transport that returns `content` as the AI's message, and records what was sent."""
    sent = {}

    def transport(url, headers, payload, timeout):
        sent.update(url=url, headers=headers, payload=payload, timeout=timeout)
        return {"choices": [{"message": {"content": content}}]}
    return transport, sent


def failing_with(error):
    def transport(url, headers, payload, timeout):
        raise error
    return transport


def good_reply():
    return json.dumps({"requests": [
        {"request_type": "allergy", "source_text": "Mrs [NAME] in [ROOM] is coeliac",
         "details": {"person": "Mrs [NAME]", "allergens": ["cereals_gluten"], "kind": "allergy"}},
        {"request_type": "celebration", "source_text": "Anniversary Friday, could we have a cake?",
         "details": {"occasion": "anniversary", "date": "2026-12-04", "request": "cake"}},
    ]})


def extractor(transport):
    return LLMExtractor("https://example.test/v1", "test-key", "test-model", transport=transport)


def test_llm_extractor_implements_the_interface():
    assert isinstance(extractor(reply_with("{}")[0]), RequestExtractor)


def test_good_reply_becomes_requests_with_the_guest_name_restored():
    transport, _ = reply_with(good_reply())
    requests = extractor(transport).extract(NOTE, CONTEXT)
    assert [r.request_type for r in requests] == ["allergy", "celebration"]
    assert requests[0].details["person"] == "Mrs Murphy"
    assert requests[0].details["allergens"] == ["cereals_gluten"]
    assert requests[1].details["date"] == "2026-12-04"


def test_name_and_room_are_removed_before_sending():
    transport, sent = reply_with(good_reply())
    extractor(transport).extract(NOTE, CONTEXT)
    message = sent["payload"]["messages"][1]["content"]
    assert "Murphy" not in message and "Rm 3" not in message
    assert "[NAME]" in message and "[ROOM]" in message


def test_anonymise_also_removes_other_titled_names():
    assert anonymise("Ask Mr Walsh about room 11", None) == "Ask Mr [NAME] about [ROOM]"


def test_request_sends_calendar_temperature_zero_key_and_timeout():
    transport, sent = reply_with(good_reply())
    extractor(transport).extract(NOTE, CONTEXT)
    message = sent["payload"]["messages"][1]["content"]
    assert "Friday = 2026-12-04" in message
    assert sent["payload"]["temperature"] == 0
    assert sent["headers"]["Authorization"] == "Bearer test-key"
    assert sent["timeout"] == 20
    assert sent["url"] == "https://example.test/v1/chat/completions"


def test_reply_wrapped_in_a_code_fence_is_accepted():
    requests = parse_reply("```json\n" + good_reply() + "\n```")
    assert len(requests) == 2


def test_note_with_nothing_for_the_kitchen_returns_empty_list():
    assert parse_reply('{"requests": []}') == []


def test_invalid_json_raises_extractor_error():
    with pytest.raises(ExtractorError):
        extractor(reply_with("Sorry, I can't help with that.")[0]).extract(NOTE, CONTEXT)


def test_unknown_request_type_raises_extractor_error():
    bad = json.dumps({"requests": [{"request_type": "room_service", "details": {}}]})
    with pytest.raises(ExtractorError, match="unknown request type"):
        parse_reply(bad)


def test_missing_requests_list_raises_extractor_error():
    with pytest.raises(ExtractorError):
        parse_reply('{"answer": "allergy"}')


def test_timeout_raises_extractor_error():
    with pytest.raises(ExtractorError, match="did not respond"):
        extractor(failing_with(socket.timeout("timed out"))).extract(NOTE, CONTEXT)


def test_wrong_api_key_gives_a_clear_message():
    error = urllib.error.HTTPError("https://example.test", 401, "Unauthorized", {}, None)
    with pytest.raises(ExtractorError, match="LLM_API_KEY"):
        extractor(failing_with(error)).extract(NOTE, CONTEXT)


def test_missing_settings_are_reported_clearly():
    with pytest.raises(ValueError, match="LLM_BASE_URL"):
        LLMExtractor("", None, "")


def test_unreachable_service_message_includes_the_reason():
    error = urllib.error.URLError("getaddrinfo failed")
    with pytest.raises(ExtractorError, match="getaddrinfo failed"):
        extractor(failing_with(error)).extract(NOTE, CONTEXT)


def test_requests_name_the_app_as_user_agent():
    seen = {}

    def transport(url, headers, payload, timeout):
        seen.update(headers)
        return {"choices": [{"message": {"content": '{"requests": []}'}}]}

    extractor(transport).extract(NOTE, CONTEXT)
    assert seen["User-Agent"].startswith("is3329-handoff")