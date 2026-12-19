"""The ``account`` sign-in: a ROUVY email and password, exchanged for a website session.

``AccountLogin`` submits the website's sign-in form and keeps the cookies it answers with.
Sessions last as long as ROUVY lets them; when the site sends a request back to its sign-in
page, the login is repeated once and the request is sent again.

ROUVY's firewall can refuse a program. ``signer`` is where ROUVY's remedy goes, whatever it
turns out to be: it receives every request, sign-in included, right before it is sent, and
returns it with the headers or signature ROUVY asked for. This module never tries to look
like a browser or to solve a challenge.
"""

from __future__ import annotations

import json
from collections.abc import Callable, Mapping
from threading import RLock, local
from typing import Any, Protocol
from urllib.parse import urlencode, urlsplit

from codapact.runtime import AuthContext, HttpRequest, HttpResponse, response_cookies
from codapact.runtime.auth import with_headers
from codapact.runtime.errors import AuthError

from ._site import FORM, USER_AGENT, asks_to_sign_in, check_blocked, parse, redirect_of

SCHEME = "account"
ORIGIN = "https://riders.rouvy.com"
"""The only origin a password, a session, or ROUVY's headers are ever sent to."""
HEADERS_VARIABLE = "REQUEST_HEADERS"

Signer = Callable[[HttpRequest], HttpRequest]
"""Adds what ROUVY asks of a known program: fixed headers, or a signature per request."""

_REJECTED = (
    "auth/invalid-credential",
    "auth/invalid-login-credentials",
    "auth/wrong-password",
    "auth/user-not-found",
    "auth/invalid-email",
)


class InvalidCredentialsError(AuthError):
    """ROUVY refused the email and password."""


class AccountDisabledError(InvalidCredentialsError):
    """ROUVY knows the account but has disabled it."""


class SignInUnavailableError(AuthError):
    """ROUVY did not judge the credentials: too many attempts, or its sign-in failed."""

    upstream = True


class TooManySignInsError(SignInUnavailableError):
    """ROUVY pauses sign-ins for a while."""


class SessionStore(Protocol):
    """Where session cookies are kept between requests."""

    def load(self, email: str) -> dict[str, str]:
        """Return the cookies saved for ``email``, or an empty mapping."""
        ...

    def save(self, email: str, cookies: dict[str, str]) -> None:
        """Keep ``cookies`` for ``email``; an empty mapping forgets them."""
        ...


class MemorySessions:
    """Session cookies for the life of the process."""

    def __init__(self) -> None:
        """Start without sessions."""
        self._cookies: dict[str, dict[str, str]] = {}

    def load(self, email: str) -> dict[str, str]:
        """Return the cookies saved for ``email``."""
        return dict(self._cookies.get(email, {}))

    def save(self, email: str, cookies: dict[str, str]) -> None:
        """Keep ``cookies`` for ``email``."""
        self._cookies[email] = dict(cookies)


class AccountLogin:
    """Authenticator for the ``account`` scheme. Safe to share between threads."""

    def __init__(
        self,
        email: str,
        password: str,
        http: Any,
        *,
        sessions: SessionStore | None = None,
        signer: Signer | None = None,
        origin: str = ORIGIN,
    ) -> None:
        """Sign in as ``email`` through the transport ``http``."""
        self._email = email.strip()
        self._password = password
        self._http = http
        self._sessions = sessions or MemorySessions()
        self._signer = signer
        self._origin = origin.rstrip("/")
        self._lock = RLock()
        self._used = local()

    def __repr__(self) -> str:
        """Never show the email or the password."""
        return f"AccountLogin(origin={self._origin!r})"

    def authenticate(self, request: HttpRequest, scheme: Any) -> HttpRequest:
        """Add the session's cookies, signing in first when there is no session."""
        parts = urlsplit(request.url)
        if f"{parts.scheme}://{parts.netloc}" != self._origin:
            raise AuthError(
                f"the {SCHEME} sign-in only sends its session to {self._origin}, "
                f"not {parts.scheme}://{parts.netloc}"
            )
        with self._lock:
            cookies = self._sessions.load(self._email) or self.login()
        self._used.cookies = cookies
        jar = "; ".join(f"{name}={value}" for name, value in cookies.items())
        return self._sign(with_headers(request, {"Cookie": jar}))

    def expired(self, response: HttpResponse, scheme: Any) -> bool:
        """Report a request the site sent back to sign-in; keep cookies it renewed."""
        if asks_to_sign_in(response):
            return True
        renewed = response_cookies(response)
        if renewed and response.status < 400:
            with self._lock:
                current = self._sessions.load(self._email)
                merged = {k: v for k, v in {**current, **renewed}.items() if v}
                if current and merged and merged != current:
                    self._sessions.save(self._email, merged)
        return False

    def refresh(self, scheme: Any) -> bool:
        """Sign in again after the site ended the session.

        Requests that find the same session ended share one new sign-in.
        """
        with self._lock:
            current = self._sessions.load(self._email)
            if not current or current == getattr(self._used, "cookies", current):
                self.login()
        return True

    def login(self) -> dict[str, str]:
        """Submit the sign-in form and return the new session's cookies."""
        with self._lock:
            self._sessions.save(self._email, {})
            fields = {"email": self._email, "password": self._password}
            headers = {"Accept": "*/*", "Content-Type": FORM, "User-Agent": USER_AGENT}
            request = HttpRequest(
                "POST", f"{self._origin}/login.data", headers, urlencode(fields).encode("ascii")
            )
            response = self._http.send(self._sign(request))
            _check(response)
            cookies = {k: v for k, v in response_cookies(response).items() if v}
            if not cookies:
                raise SignInUnavailableError("ROUVY accepted the sign-in but started no session")
            self._sessions.save(self._email, cookies)
            return cookies

    def _sign(self, request: HttpRequest) -> HttpRequest:
        return self._signer(request) if self._signer else request


def _check(response: HttpResponse) -> None:
    """Raise unless the sign-in form was accepted.

    The site's answer to a rejected form repeats the password, so nothing from it but the
    known reason codes ever reaches an error message.
    """
    check_blocked(response)
    if response.status == 429:
        raise TooManySignInsError("ROUVY limits sign-ins (HTTP 429); try again later")
    if response.status >= 500:
        raise SignInUnavailableError(f"ROUVY's sign-in failed (HTTP {response.status})")
    if 300 <= response.status < 400:
        return
    root = parse("sign-in", response)
    if redirect_of(root) is not None:
        return
    data = root.get("data") if isinstance(root, dict) else None
    rejected = isinstance(data, dict) and data.get("status") == "error"
    if response.status < 400 and not rejected and not (isinstance(root, dict) and "error" in root):
        return
    reasons = json.dumps(data.get("error") if isinstance(data, dict) else None).lower()
    if any(code in reasons for code in _REJECTED):
        raise InvalidCredentialsError("ROUVY refused the email and password")
    if "auth/user-disabled" in reasons:
        raise AccountDisabledError("this ROUVY account is disabled")
    if "auth/too-many-requests" in reasons:
        raise TooManySignInsError("ROUVY paused sign-ins after too many attempts; try later")
    raise SignInUnavailableError("ROUVY refused the sign-in without a known reason")


class HeaderSigner:
    """A ``signer`` that adds the same headers to every request."""

    def __init__(self, headers: Mapping[str, str]) -> None:
        """Refuse headers that cannot be sent."""
        for name, value in headers.items():
            if not name or any(ord(c) < 33 or ord(c) > 126 or c == ":" for c in name):
                raise AuthError("a request header has an invalid name")
            if any(ord(c) < 32 or ord(c) > 126 for c in value):
                raise AuthError(f"request header {name} has an invalid value")
        self._headers = dict(headers)

    def __repr__(self) -> str:
        """Show the names only: the values may be keys."""
        return f"HeaderSigner({sorted(self._headers)})"

    def __call__(self, request: HttpRequest) -> HttpRequest:
        """Return ``request`` with the headers set."""
        return with_headers(request, self._headers)


class StoredSessions:
    """Session cookies kept in the CLI's credential store, one set per account."""

    def __init__(self, context: AuthContext) -> None:
        """Use the store ``auth login`` writes to."""
        self._store = context.store
        self._key = context.session_key(SCHEME)

    def _all(self) -> dict[str, Any]:
        sessions = (self._store.load(self._key) or {}).get("sessions")
        return dict(sessions) if isinstance(sessions, dict) else {}

    def load(self, email: str) -> dict[str, str]:
        """Return the cookies saved for ``email``."""
        cookies = self._all().get(email.lower())
        return dict(cookies) if isinstance(cookies, dict) else {}

    def save(self, email: str, cookies: dict[str, str]) -> None:
        """Keep ``cookies`` for ``email``; an empty mapping forgets them."""
        sessions = self._all()
        had = sessions.pop(email.lower(), None)
        if cookies:
            sessions[email.lower()] = dict(cookies)
        if cookies or had is not None:
            self._store.save(self._key, {"sessions": sessions})


def header_signer(context: AuthContext) -> HeaderSigner | None:
    """Read the headers ROUVY assigned from ``ROUVY_REQUEST_HEADERS`` (a JSON object)."""
    name = f"{context.env_prefix}_{HEADERS_VARIABLE}"
    raw = context.environ.get(name, "").strip()
    if not raw:
        return None
    try:
        headers = json.loads(raw)
    except ValueError:
        headers = None
    if not isinstance(headers, dict) or not all(isinstance(v, str) for v in headers.values()):
        raise AuthError(f'{name} must be a JSON object of headers, such as {{"X-Name": "value"}}')
    return HeaderSigner(headers)


def provider(context: AuthContext) -> dict[str, AccountLogin]:
    """Offer the sign-in to the CLI once an email and password are set."""
    fields = context.fields(SCHEME, required=False)
    if not fields.get("email") or not fields.get("password"):
        return {}
    return {
        SCHEME: AccountLogin(
            fields["email"],
            fields["password"],
            context.http,
            sessions=StoredSessions(context),
            signer=header_signer(context),
        )
    }
