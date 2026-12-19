"""The email and password sign-in (handlers/account.py)."""

from __future__ import annotations

import json
import threading
from concurrent.futures import ThreadPoolExecutor
from types import SimpleNamespace
from typing import Any

import pytest
from codapact.runtime import HttpRequest, HttpResponse
from codapact.runtime.errors import AuthError, ClientError
from codapact.runtime.oauth import MemoryTokenStore
from codapact_rouvy._account import (
    AccountDisabledError,
    AccountLogin,
    HeaderSigner,
    InvalidCredentialsError,
    MemorySessions,
    SignInUnavailableError,
    StoredSessions,
    TooManySignInsError,
    provider,
)
from codapact_rouvy._site import USER_AGENT, BlockedError
from wire import (
    EMAIL,
    ORIGIN,
    PASSWORD,
    FakeHttp,
    challenge,
    page,
    redirect,
    rejected_login,
    signed_in,
    stream,
)

REQUEST = HttpRequest("GET", f"{ORIGIN}/feed.data", {"Accept": "*/*"})


def login(http: FakeHttp, **options: Any) -> AccountLogin:
    return AccountLogin(EMAIL, PASSWORD, http, **options)


def context(
    store: MemoryTokenStore | None = None,
    environ: dict[str, str] | None = None,
    fields: dict[str, str] | None = None,
    http: FakeHttp | None = None,
) -> Any:
    saved = {"email": EMAIL, "password": PASSWORD} if fields is None else fields
    return SimpleNamespace(
        environ=environ or {},
        env_prefix="ROUVY",
        store=store or MemoryTokenStore(),
        http=http or FakeHttp(),
        fields=lambda scheme, required=True: dict(saved),
        session_key=lambda scheme: f"{scheme}.session",
    )


def test_the_first_request_submits_the_sign_in_form() -> None:
    http = FakeHttp(signed_in())
    request = login(http).authenticate(REQUEST, None)
    sent = http.sent[0]
    assert (sent.method, http.target(0)) == ("POST", "/login.data")
    assert http.form(0) == {"email": EMAIL, "password": PASSWORD}
    assert sent.headers["User-Agent"] == USER_AGENT
    assert request.headers == {"Accept": "*/*", "Cookie": "__session=session-1"}


def test_a_session_is_reused() -> None:
    http = FakeHttp(signed_in())
    account = login(http)
    account.authenticate(REQUEST, None)
    account.authenticate(REQUEST, None)
    assert len(http.sent) == 1


def test_the_session_never_leaves_rouvy() -> None:
    http = FakeHttp()
    with pytest.raises(AuthError, match="only sends its session to"):
        login(http).authenticate(HttpRequest("GET", "https://example.com/feed.data"), None)
    assert http.sent == []


@pytest.mark.parametrize("location", ["/login", "/login?redirectTo=%2Ffeed", "/en/login", f"{ORIGIN}/login", "/sign-in"])
def test_a_redirect_to_sign_in_means_the_session_ended(location: str) -> None:
    assert login(FakeHttp()).expired(redirect(location), None)


@pytest.mark.parametrize(
    "response",
    [HttpResponse(401, {}, b""), HttpResponse(302, {"Location": "/login"}, b"")],
)
def test_plain_http_answers_also_end_the_session(response: HttpResponse) -> None:
    assert login(FakeHttp()).expired(response, None)


@pytest.mark.parametrize("response", [redirect("/feed"), page(feed={"note": 'a "redirect" to /login'}), HttpResponse(200, {}, b'"redirect"')])
def test_other_answers_keep_the_session(response: HttpResponse) -> None:
    assert not login(FakeHttp()).expired(response, None)


def test_refresh_replaces_the_session() -> None:
    http = FakeHttp(signed_in("old"), signed_in("new"))
    account = login(http)
    account.authenticate(REQUEST, None)
    assert account.refresh(None)
    assert account.authenticate(REQUEST, None).headers["Cookie"] == "__session=new"


def test_cookies_the_site_renews_are_kept() -> None:
    sessions = MemorySessions()
    sessions.save(EMAIL, {"__session": "old", "lang": "en"})
    account = login(FakeHttp(), sessions=sessions)
    renewed = HttpResponse(200, {"Set-Cookie": "__session=new; Path=/\nlang=; Max-Age=0"}, b"")
    assert not account.expired(renewed, None)
    assert sessions.load(EMAIL) == {"__session": "new"}


@pytest.mark.parametrize("code", ["auth/invalid-credential", "auth/wrong-password", "auth/user-not-found", "auth/user-disabled"])
def test_refused_credentials(code: str) -> None:
    with pytest.raises(InvalidCredentialsError) as caught:
        login(FakeHttp(rejected_login(code))).login()
    assert PASSWORD not in str(caught.value)
    assert not caught.value.upstream


@pytest.mark.parametrize(
    "response",
    [
        rejected_login("auth/too-many-requests"),
        rejected_login("something new"),
        stream({"error": "broken"}, 400),
        HttpResponse(429, {}, b""),
        HttpResponse(503, {"Content-Type": "text/html"}, b"<html>"),
        redirect("/feed"),  # accepted, but without a cookie
    ],
)
def test_failures_that_say_nothing_about_the_credentials(response: HttpResponse) -> None:
    with pytest.raises(SignInUnavailableError) as caught:
        login(FakeHttp(response)).login()
    assert PASSWORD not in str(caught.value)
    assert caught.value.upstream


def test_the_firewall_is_named() -> None:
    with pytest.raises(BlockedError, match="firewall"):
        login(FakeHttp(challenge())).login()


def test_a_web_page_instead_of_an_answer_is_an_error() -> None:
    with pytest.raises(ClientError, match="web page"):
        login(FakeHttp(HttpResponse(200, {"Content-Type": "text/html"}, b"<html>"))).login()


def test_a_failed_sign_in_drops_the_old_session() -> None:
    sessions = MemorySessions()
    sessions.save(EMAIL, {"__session": "old"})
    with pytest.raises(InvalidCredentialsError):
        login(FakeHttp(rejected_login("auth/wrong-password")), sessions=sessions).refresh(None)
    assert sessions.load(EMAIL) == {}


def test_the_signer_sees_every_request_complete() -> None:
    seen: list[HttpRequest] = []

    def signer(request: HttpRequest) -> HttpRequest:
        seen.append(request)
        return HeaderSigner({"X-Signature": str(len(seen))})(request)

    http = FakeHttp(signed_in())
    request = login(http, signer=signer).authenticate(REQUEST, None)
    assert http.sent[0].headers["X-Signature"] == "1"
    assert request.headers["X-Signature"] == "2"
    assert seen[0].body
    assert seen[1].headers["Cookie"] == "__session=session-1"


def test_nothing_secret_is_shown() -> None:
    shown = repr(login(FakeHttp())) + repr(HeaderSigner({"X-Key": "hidden-value"}))
    assert PASSWORD not in shown
    assert EMAIL not in shown
    assert "hidden-value" not in shown


@pytest.mark.parametrize("headers", [{"": "x"}, {"X Key": "x"}, {"X:Key": "x"}, {"X-Key": "a\r\nb"}])
def test_headers_that_cannot_be_sent_are_refused(headers: dict[str, str]) -> None:
    with pytest.raises(AuthError):
        HeaderSigner(headers)


def test_the_cli_needs_both_fields() -> None:
    assert provider(context(fields={"email": EMAIL})) == {}
    assert provider(context(fields={})) == {}


def test_the_cli_keeps_one_session_per_account() -> None:
    store = MemoryTokenStore()
    provider(context(store, http=FakeHttp(signed_in())))["account"].authenticate(REQUEST, None)
    other = {"email": "other@example.com", "password": "x"}
    second = provider(context(store, fields=other, http=FakeHttp(signed_in("session-2"))))
    assert second["account"].authenticate(REQUEST, None).headers["Cookie"] == "__session=session-2"
    again = provider(context(store))["account"].authenticate(REQUEST, None)
    assert again.headers["Cookie"] == "__session=session-1"
    StoredSessions(context(store)).save(EMAIL, {})
    assert StoredSessions(context(store)).load(EMAIL) == {}


def test_the_cli_adds_the_headers_rouvy_assigned() -> None:
    environ = {"ROUVY_REQUEST_HEADERS": json.dumps({"X-Partner": "key-1"})}
    http = FakeHttp(signed_in())
    request = provider(context(environ=environ, http=http))["account"].authenticate(REQUEST, None)
    assert http.sent[0].headers["X-Partner"] == request.headers["X-Partner"] == "key-1"


@pytest.mark.parametrize("value", ["not json", "[]", '{"X-Key": 1}'])
def test_malformed_headers_are_explained(value: str) -> None:
    with pytest.raises(AuthError, match="ROUVY_REQUEST_HEADERS must be a JSON object"):
        provider(context(environ={"ROUVY_REQUEST_HEADERS": value}))


def test_a_disabled_account_and_a_pause_have_their_own_errors() -> None:
    with pytest.raises(AccountDisabledError):
        login(FakeHttp(rejected_login("auth/user-disabled"))).login()
    with pytest.raises(TooManySignInsError):
        login(FakeHttp(rejected_login("auth/too-many-requests"))).login()


def test_requests_that_find_the_session_ended_share_one_sign_in() -> None:
    sessions = MemorySessions()
    sessions.save(EMAIL, {"__session": "ended"})
    http = FakeHttp(signed_in("session-2"))
    account = login(http, sessions=sessions)
    both_sent = threading.Barrier(2)

    def send(_: int) -> str:
        account.authenticate(REQUEST, None)
        both_sent.wait(timeout=5)
        assert account.refresh(None)
        return account.authenticate(REQUEST, None).headers["Cookie"]

    with ThreadPoolExecutor(2) as pool:
        assert list(pool.map(send, range(2))) == ["__session=session-2"] * 2
    assert len(http.sent) == 1
