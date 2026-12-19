"""Requests and answers of the website protocol (handlers/site.py), through the client."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

import pytest
from codapact.runtime import HttpRequest, HttpResponse, StaticAuth
from codapact.runtime.errors import ApiError, AuthError, ClientError
from codapact_rouvy import Client
from codapact_rouvy._account import AccountLogin, MemorySessions
from codapact_rouvy._site import USER_AGENT, BlockedError, RateLimitedError
from wire import (
    EMAIL,
    PASSWORD,
    FakeHttp,
    Typed,
    challenge,
    page,
    redirect,
    signed_in,
    stream,
)

CHANGED = {"data": {"status": "success"}}


def client(*responses: HttpResponse) -> tuple[Client, FakeHttp]:
    """A client that is already signed in."""
    http = FakeHttp(*responses)
    sessions = MemorySessions()
    sessions.save(EMAIL, {"__session": "session-1"})
    account = AccountLogin(EMAIL, PASSWORD, http, sessions=sessions)
    return Client(transport=http, middleware=[], auth=StaticAuth({"account": account})), http


def test_a_page_is_read_from_its_data_address() -> None:
    rouvy, http = client(page(**{"profile.($id).career": {"careerComparison": {"level": 7}}}))
    assert rouvy.profile.get_career()["career_comparison"] == {"level": 7}
    sent = http.sent[0]
    assert (sent.method, sent.url) == ("GET", "https://riders.rouvy.com/profile/career.data")
    assert sent.headers["Cookie"] == "__session=session-1"
    assert sent.headers["User-Agent"] == USER_AGENT


def test_a_layout_and_its_page_are_merged() -> None:
    rouvy, _ = client(page(**{"challenges.$id": {"a": 1}, "challenges.$id._index": {"b": 2}}))
    assert rouvy.challenges.get_challenge(id="c1") == {"a": 1, "b": 2}


def test_a_page_part_without_data_is_empty() -> None:
    parts = {"routes/_main.challenges.$id": {}, "routes/_main.challenges.$id._index": {"data": None}}
    rouvy, _ = client(stream(parts))
    assert rouvy.challenges.get_challenge(id="c1") == {}


def test_search_filters_repeat_lists_and_lowercase_booleans() -> None:
    rouvy, http = client(page(**{"routes.search": {}}))
    rouvy.routes.search_routes(search_query="alps & lakes", country=["it", "ch"], created_by_self=False)
    assert http.target() == "/routes/search.data?searchQuery=alps+%26+lakes&country=it&country=ch&createdBySelf=false"


def test_ids_are_escaped_in_the_path() -> None:
    rouvy, http = client(page(**{"activity.$id": {}}))
    rouvy.activities.get_activity(id="a/../b?c")
    assert http.target() == "/activity/a%2F..%2Fb%3Fc.data"


def test_a_change_submits_the_pages_form() -> None:
    rouvy, http = client(stream(CHANGED))
    rouvy.account.update_body_metrics(weight=70.5, height=180, units="METRIC")
    assert (http.sent[0].method, http.target()) == ("POST", "/user-settings.data?index")
    assert http.form() == {"intent": "update-units", "weight": "70.5", "height": "180", "units": "METRIC"}


def test_lists_travel_as_json_or_commas_where_the_site_wants_them() -> None:
    rouvy, http = client(stream(CHANGED), stream(CHANGED))
    rouvy.account.update_zones(type_="power", zones=[55, 75, 90], value=250, ftp_source="MANUAL")
    assert json.loads(http.form()["zones"]) == [55, 75, 90]
    rouvy.account.mark_notifications_seen(notification_ids=["n1", "n2"])
    assert http.form() == {"notificationIds": "n1,n2"}


def test_a_path_id_is_repeated_in_the_form_only_where_needed() -> None:
    rouvy, http = client(stream(CHANGED), stream(CHANGED))
    rouvy.events.join_event(event_id="e1")
    assert (http.target(), http.form()) == ("/events/e1.data", {"intent": "register", "eventId": "e1"})
    rouvy.challenges.join_challenge(id="c1")
    assert (http.target(), http.form()) == ("/challenges/c1.data", {"intent": "register"})


def test_reads_the_site_sends_as_forms_stay_reads() -> None:
    weeks = {"data": {"0": {"weekStart": "2026-12-07", "weekEnd": "2026-12-13", "metrics": []}}}
    rouvy, http = client(stream(weeks))
    rouvy.activities.get_month_stats(year=2026, month=12)
    assert (http.target(), http.form()) == ("/resources/activity-stats.data", {"year": "2026", "month": "12"})


def test_files_are_uploaded_as_multipart(tmp_path: Path) -> None:
    workout = tmp_path / "intervals.zwo"
    workout.write_bytes(b"<workout_file/>")
    rouvy, http = client(stream(CHANGED))
    rouvy.workouts.import_workout(file=workout)
    body = http.sent[0].body or b""
    assert http.sent[0].headers["Content-Type"].startswith("multipart/form-data; boundary=")
    assert b'name="file"; filename="intervals.zwo"' in body
    assert b"<workout_file/>" in body


def test_downloads_are_returned_as_bytes() -> None:
    rouvy, http = client(HttpResponse(200, {"Content-Type": "application/zip"}, b"PK"))
    assert rouvy.activities.download_images(id="a1", filename="ride") == b"PK"
    assert http.target() == "/resources/download-activity-images/a1?filename=ride"


def test_the_assistant_speaks_plain_json() -> None:
    rouvy, http = client(HttpResponse(200, {}, b'{"reply": "Hi"}'), HttpResponse(200, {}, b"Hi"), HttpResponse(204, {}, b""))
    assert rouvy.assistant.ask_assistant(message="Hello") == {"reply": "Hi"}
    assert (http.target(), json.loads(http.sent[0].body or b"")) == ("/resources/ai-chat", {"message": "Hello"})
    assert rouvy.assistant.ask_assistant(message="Hello") == {"text": "Hi"}
    assert rouvy.assistant.clear_assistant() == {}
    assert (http.sent[2].method, http.sent[2].body) == ("DELETE", None)


@pytest.mark.parametrize(
    ("response", "expected"),
    [
        (redirect("/friends"), {"redirect": "/friends"}),
        (stream({"data": None}), {}),
        (stream({"data": True}), {"value": True}),
        (HttpResponse(204, {}, b""), {}),
    ],
)
def test_what_a_change_answers(response: HttpResponse, expected: dict[str, Any]) -> None:
    rouvy, _ = client(response)
    assert rouvy.friends.remove_friend(friend_id="f1") == expected


def test_a_rejected_change_shows_the_reason_but_not_the_input() -> None:
    answer = {"status": "error", "initialValue": {"weight": "secret-input"}, "error": {"weight": ["Too low"]}}
    rouvy, _ = client(stream({"data": answer}))
    with pytest.raises(ApiError, match="weight: Too low") as caught:
        rouvy.account.update_body_metrics(weight=1, height=180, units="METRIC")
    assert caught.value.payload == {"messages": ["weight: Too low"]}


def test_a_missing_page_keeps_its_status() -> None:
    error = {"error": Typed("ErrorResponse", "No such route", 404, "Not Found")}
    rouvy, _ = client(stream({"routes/_main.route.$id": error}, 404))
    with pytest.raises(ApiError, match="No such route") as caught:
        rouvy.routes.get_route(id="0")
    assert caught.value.status == 404


def test_an_error_elsewhere_on_the_page_is_reported() -> None:
    error = {"error": Typed("ErrorResponse", None, 403, "Forbidden")}
    rouvy, _ = client(stream({"routes/_main": error}))
    with pytest.raises(ApiError, match="Forbidden") as caught:
        rouvy.profile.get_career()
    assert caught.value.status == 403


def test_a_page_that_redirects_names_the_target() -> None:
    rouvy, _ = client(redirect("/profile/overview"))
    with pytest.raises(ApiError) as caught:
        rouvy.profile.get_rider_social(id="r1")
    assert caught.value.location == "/profile/overview"


def test_a_changed_website_is_explained() -> None:
    rouvy, _ = client(page(renamed={}))
    with pytest.raises(ClientError, match="the website has changed"):
        rouvy.profile.get_career()


@pytest.mark.parametrize(
    ("response", "message"),
    [
        (HttpResponse(200, {"Content-Type": "text/html"}, b"<html>"), "web page instead of data"),
        (HttpResponse(200, {}, b"nonsense"), "cannot read ROUVY's answer"),
        (stream(["unexpected"]), "unknown shape"),
    ],
)
def test_unreadable_answers(response: HttpResponse, message: str) -> None:
    rouvy, _ = client(response)
    with pytest.raises(ClientError, match=message):
        rouvy.profile.get_career()


def test_server_errors_keep_their_status() -> None:
    rouvy, _ = client(HttpResponse(500, {}, b"oops"))
    with pytest.raises(ApiError) as caught:
        rouvy.profile.get_career()
    assert caught.value.status == 500


def test_rate_limits_have_their_own_error() -> None:
    rouvy, _ = client(HttpResponse(429, {}, b""))
    with pytest.raises(RateLimitedError):
        rouvy.profile.get_career()


def test_the_firewall_has_its_own_error() -> None:
    rouvy, _ = client(challenge())
    with pytest.raises(BlockedError, match="firewall"):
        rouvy.profile.get_career()


def test_an_ended_session_is_renewed_once_and_the_request_repeated() -> None:
    career = page(**{"profile.($id).career": {"careerComparison": {}}})
    rouvy, http = client(redirect("/login"), signed_in("session-2"), career)
    rouvy.profile.get_career()
    assert [http.target(i) for i in range(3)] == ["/profile/career.data", "/login.data", "/profile/career.data"]
    assert http.sent[2].headers["Cookie"] == "__session=session-2"


def test_a_session_that_stays_refused_is_an_auth_error() -> None:
    rouvy, _ = client(redirect("/login"), signed_in(), redirect("/login"))
    with pytest.raises(AuthError, match="sign in again"):
        rouvy.profile.get_career()


def test_a_program_can_name_itself() -> None:
    http = FakeHttp(signed_in(), page(**{"profile.($id).career": {}}))

    def name(request: HttpRequest) -> HttpRequest:
        return HttpRequest(request.method, request.url, {**request.headers, "User-Agent": "my-app/1"}, request.body)

    account = AccountLogin(EMAIL, PASSWORD, http, signer=name)
    Client(transport=http, auth=StaticAuth({"account": account})).profile.get_career()
    assert {r.headers["User-Agent"] for r in http.sent} == {"my-app/1"}


def test_the_overview_includes_the_profile_header() -> None:
    header = {"careerData": {"historyData": {"currentPoints": 10}}, "friendsCount": 2}
    rouvy, _ = client(page(**{"profile.($id)": header, "profile.($id).overview": {"activities": []}}))
    overview = rouvy.profile.get_overview()
    assert overview["career_data"]["history_data"]["current_points"] == 10
    assert (overview["friends_count"], overview["activities"]) == (2, [])
