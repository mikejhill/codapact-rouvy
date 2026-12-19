"""Invented ROUVY answers, encoded the way the website encodes them."""

from __future__ import annotations

import json
from typing import Any
from urllib.parse import parse_qsl, urlsplit

from codapact.runtime import HttpRequest, HttpResponse

ORIGIN = "https://riders.rouvy.com"
EMAIL = "rider@example.com"
PASSWORD = "correct horse"
STREAM = {"Content-Type": "text/x-script; charset=utf-8"}


class Typed:
    """A typed turbo-stream value: ``Typed("ErrorResponse", data, 404, "Not Found")``."""

    def __init__(self, tag: str, *args: Any) -> None:
        self.tag = tag
        self.args = args


def encode(root: Any) -> str:
    """Encode JSON values and ``Typed`` values as a one-line turbo-stream body."""
    table: list[Any] = []

    def put(value: Any) -> int:
        if value is None:
            return -5
        index = len(table)
        table.append(None)
        if isinstance(value, Typed):
            table[index] = [value.tag, *(put(item) for item in value.args)]
        elif isinstance(value, dict):
            table[index] = {f"_{put(key)}": put(item) for key, item in value.items()}
        elif isinstance(value, list):
            table[index] = [put(item) for item in value]
        else:
            table[index] = value
        return index

    put(root)
    return json.dumps(table) + "\n"


def stream(root: Any, status: int = 200, headers: dict[str, str] | None = None) -> HttpResponse:
    return HttpResponse(status, {**STREAM, **(headers or {})}, encode(root).encode())


def page(**routes: Any) -> HttpResponse:
    """A page's answer: ``page(feed={...})`` is the data of ``routes/_main.feed``."""
    parts = {f"routes/_main.{name}": {"data": data} for name, data in routes.items()}
    return stream({"root": {"data": {"locale": "en"}}, **parts})


def redirect(location: str) -> HttpResponse:
    target = {"redirect": location, "status": 302, "revalidate": False, "reload": False}
    return stream(Typed("SingleFetchRedirect", target), 202)


def signed_in(session: str = "session-1") -> HttpResponse:
    response = redirect("/feed")
    cookie = f"__session={session}; Path=/; HttpOnly; Secure"
    return HttpResponse(response.status, {**response.headers, "Set-Cookie": cookie}, response.body)


def rejected_login(code: str) -> HttpResponse:
    """The site repeats the submitted values, password included."""
    values = {"email": EMAIL, "password": PASSWORD}
    return stream({"data": {"status": "error", "initialValue": values, "error": {"": [code]}}})


def challenge() -> HttpResponse:
    headers = {"Content-Type": "text/html; charset=UTF-8", "cf-mitigated": "challenge"}
    return HttpResponse(403, headers, b"<!DOCTYPE html><title>Just a moment...</title>")


class FakeHttp:
    """Answers requests from a queue and records what was sent."""

    def __init__(self, *responses: HttpResponse) -> None:
        self.responses = list(responses)
        self.sent: list[HttpRequest] = []

    def send(self, request: HttpRequest) -> HttpResponse:
        self.sent.append(request)
        return self.responses.pop(0)

    def form(self, index: int = -1) -> dict[str, str]:
        return dict(parse_qsl((self.sent[index].body or b"").decode(), keep_blank_values=True))

    def target(self, index: int = -1) -> str:
        parts = urlsplit(self.sent[index].url)
        return parts.path + (f"?{parts.query}" if parts.query else "")
