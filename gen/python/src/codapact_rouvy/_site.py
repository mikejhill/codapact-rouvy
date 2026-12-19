"""Carry operations over the ROUVY website's own data requests.

A page's data is a ``GET`` of ``<path>.data``; a change is the form the page would submit,
sent as a ``POST`` to the same kind of address. Each operation's ``x-codapact-protocol``
options in ``contracts/rouvy.yaml`` say how it travels:

=============  ==========================================================================
``path``       the site's address, when it differs from the contract's path
``routes``     the page parts whose data make up the result, merged in order
``form``       fixed form fields, such as ``intent``
``both``       path parameters the form repeats
``csv``        list fields sent as one comma-separated value
``json``       fields sent as JSON text
``encoding``   ``form`` (default), ``multipart``, or ``json``
``method``     the site's HTTP method, when it is not ``GET`` or ``POST``
``raw``        the answer is a file, not data
``bare``       the address takes no ``.data`` suffix and answers in plain JSON or text
=============  ==========================================================================
"""

from __future__ import annotations

import json
import re
from collections.abc import Mapping
from importlib.metadata import PackageNotFoundError, version
from typing import Any
from urllib.parse import quote, urlencode, urlsplit

from codapact.model.api import CustomBinding, HttpBinding, Operation, ParamLocation
from codapact.runtime import HttpRequest, HttpResponse, send_authorized
from codapact.runtime.errors import ApiError, ClientError
from codapact.runtime.protocols.http import encode_body

from ._turbo_stream import Tagged, TurboStreamError, decode

FORM = "application/x-www-form-urlencoded"
"""How the website's forms travel, unless an operation's ``encoding`` says otherwise."""
MEDIA = {"form": FORM, "multipart": "multipart/form-data", "json": "application/json"}


def _user_agent() -> str:
    try:
        release = version("codapact-rouvy")
    except PackageNotFoundError:
        release = "0"
    return f"codapact-rouvy/{release} (+https://github.com/mikejhill/codapact-rouvy)"


USER_AGENT = _user_agent()
"""Names this program honestly in every request, so ROUVY can recognize it."""


class BlockedError(ClientError):
    """ROUVY's firewall (Cloudflare) refused the request before the website saw it."""


class RateLimitedError(ApiError):
    """ROUVY asked for fewer requests (HTTP 429)."""


def check_blocked(response: HttpResponse) -> None:
    """Raise ``BlockedError`` when the answer comes from the firewall, not the website."""
    page = "text/html" in (response.header("Content-Type") or "").lower()
    if response.header("cf-mitigated") or (response.status == 403 and page):
        raise BlockedError(
            f"ROUVY's firewall refused the request (HTTP {response.status}). Only ROUVY can "
            "allow this program: ask them for the headers or signing key it needs, and set "
            "them as the README's section on the firewall describes"
        )


def redirect_of(value: Any) -> str | None:
    """Return where a decoded answer redirects to, if it is a redirect."""
    if isinstance(value, Tagged) and value.tag == "SingleFetchRedirect" and value.args:
        value = value.args[0]
    if isinstance(value, dict) and isinstance(value.get("redirect"), str) and "status" in value:
        return value["redirect"]
    return None


_SIGN_IN = re.compile(r"^/(?:[a-z]{2}(?:-[a-zA-Z]{2})?/)?(?:login|sign-?in)(?:/|\.data|$)")


def asks_to_sign_in(response: HttpResponse) -> bool:
    """Whether the site answered with a redirect to its sign-in page."""
    if response.status == 401:
        return True
    location = response.header("Location") if 300 <= response.status < 400 else None
    if location is None and len(response.body) < 4096 and b'"redirect"' in response.body:
        try:
            location = redirect_of(decode(_body_text(response)))
        except TurboStreamError:
            return False
    return location is not None and bool(_SIGN_IN.match(urlsplit(location).path))


class Site:
    """Protocol handler for ``x-codapact-protocol: {name: rouvy-site}``."""

    def __init__(self, exchange: Any) -> None:
        """Keep the client's shared exchange."""
        self.exchange = exchange

    def call(self, operation: Operation, binding: CustomBinding, arguments: dict[str, Any]) -> Any:
        """Send one operation and return its decoded result."""
        options = binding.options if isinstance(binding.options, dict) else {}
        request = build(self.exchange.base_url, operation, options, arguments)
        response = send_authorized(self.exchange, operation, request)
        check_blocked(response)
        if response.status == 429:
            raise RateLimitedError(operation.name, 429, "tooManyRequests", None)
        if response.status >= 400:
            raise _failure(operation, response)
        if options.get("raw"):
            return response.body
        if options.get("bare"):
            result = _plain(response)
        elif "routes" in options:
            result = page_result(operation, response, options["routes"])
        else:
            result = action_result(operation, response)
        return self.exchange.decode(result, operation.result, "$result")


def build(
    base_url: str, operation: Operation, options: Mapping[str, Any], arguments: dict[str, Any]
) -> HttpRequest:
    """Encode ``arguments`` into the request the website's own page would send."""
    http = operation.binding(HttpBinding)
    if http is None:  # every operation in the contract has a path and a method
        raise ClientError(f"{operation.name} has no HTTP shape")
    path = str(options.get("path") or http.path)
    fields: dict[str, Any] = dict(options.get("form") or {})
    for placement in http.params:
        value = arguments.get(placement.param)
        if value is None:
            continue
        if placement.location is ParamLocation.BODY:
            fields.update({k: v for k, v in value.items() if v is not None})
            continue
        slot = "{" + placement.wire_name + "}"
        if slot in path:
            path = path.replace(slot, quote(_text(value), safe=""))
            if placement.wire_name not in options.get("both", ()):
                continue
        fields[placement.wire_name] = value
    for name in options.get("csv", ()):
        if isinstance(fields.get(name), list):
            fields[name] = ",".join(_text(item) for item in fields[name])
    for name in options.get("json", ()):
        if name in fields:
            fields[name] = json.dumps(fields[name], separators=(",", ":"))

    address, _, query = path.partition("?")
    suffix = "" if options.get("bare") or options.get("raw") else ".data"
    url = base_url.rstrip("/") + address + suffix + (f"?{query}" if query else "")
    headers = {"Accept": "*/*", "User-Agent": USER_AGENT}
    if "routes" in options or options.get("raw"):
        pairs = [
            (name, _text(item))
            for name, value in fields.items()
            for item in (value if isinstance(value, list) else [value])
        ]
        return HttpRequest("GET", url + (f"?{urlencode(pairs)}" if pairs else ""), headers)
    method = str(options.get("method") or "POST")
    if method != "POST":
        return HttpRequest(method, url, headers)
    media = MEDIA[str(options.get("encoding") or "form")]
    body, headers["Content-Type"] = encode_body(fields, media, operation.name)
    return HttpRequest("POST", url, headers, body)


def parse(operation: str, response: HttpResponse) -> Any:
    """Decode a data answer."""
    if "text/html" in (response.header("Content-Type") or "").lower():
        raise ClientError(f"{operation}: ROUVY answered with a web page instead of data")
    try:
        return decode(_body_text(response))
    except TurboStreamError as error:
        raise ClientError(f"{operation}: cannot read ROUVY's answer ({error})") from None


def page_result(operation: Operation, response: HttpResponse, routes: list[str]) -> Any:
    """Merge the data of a page's ``routes``."""
    root = parse(operation.name, response)
    location = redirect_of(root)
    if location is not None:
        raise ApiError(operation.name, 302, "redirected", None, location=location)
    if not isinstance(root, dict):
        raise ClientError(f"{operation.name}: ROUVY's answer has an unknown shape")
    merged: dict[str, Any] = {}
    for route in routes:
        part = root.get(route)
        if not isinstance(part, dict) or "error" in part:
            for candidate in (part, *root.values()):
                if isinstance(candidate, dict) and "error" in candidate:
                    raise _route_error(operation, candidate["error"])
            raise ClientError(
                f"{operation.name}: ROUVY's answer lacks {route}; the website has changed"
            )
        if isinstance(part.get("data"), dict):  # a page part may have no data
            merged.update(part["data"])
    return merged


def action_result(operation: Operation, response: HttpResponse) -> Any:
    """Return what a submitted form answered, or raise when the site rejected it."""
    if not response.body:
        return {}
    root = parse(operation.name, response)
    location = redirect_of(root)
    if location is not None:
        return {"redirect": location}
    if isinstance(root, dict) and "error" in root and "data" not in root:
        raise _route_error(operation, root["error"])
    data = root.get("data") if isinstance(root, dict) else root
    if isinstance(data, dict):
        if data.get("status") == "error" or data.get("success") is False:
            raise _rejected(operation, response.status, data)
        return data
    return {} if data is None else {"value": data}


def _rejected(operation: Operation, status: int, data: dict[str, Any]) -> ApiError:
    """Describe a rejected form by its messages only: the answer repeats what was sent."""
    messages = list(dict.fromkeys(_messages(data.get("error") or data.get("message"))))
    failure = ApiError(operation.name, status, "rejected", {"messages": messages})
    reason = "; ".join(messages) or "no reason given"
    failure.args = (f"{operation.name}: ROUVY rejected the request: {reason}",)
    return failure


def _messages(value: Any) -> list[str]:
    if isinstance(value, str):
        return [value]
    if isinstance(value, dict):
        return [f"{k}: {m}" if k else m for k, item in value.items() for m in _messages(item)]
    if isinstance(value, list):
        return [m for item in value for m in _messages(item)]
    return []


def _route_error(operation: Operation, error: Any) -> ApiError:
    """Turn a route's error into an ``ApiError`` with the site's status and text."""
    if isinstance(error, Tagged) and error.tag == "ErrorResponse":
        data, status, text = (*error.args, None, None, None)[:3]
        detail = next((t for t in (data, text) if isinstance(t, str) and t), None)
        failure = ApiError(
            operation.name,
            status if isinstance(status, int) else 500,
            None,
            {"message": detail} if detail else None,
        )
        if detail:
            failure.args = (f"{failure}: {detail}",)
        return failure
    return ApiError(operation.name, 500, "unexpectedError", None)


def _failure(operation: Operation, response: HttpResponse) -> ApiError:
    """Explain an HTTP error, reading the route's own error when there is one."""
    try:
        root = decode(_body_text(response))
    except TurboStreamError:
        root = None
    if isinstance(root, dict):
        for part in (root, *root.values()):
            if isinstance(part, dict) and isinstance(part.get("error"), Tagged):
                return _route_error(operation, part["error"])
        if isinstance(root.get("data"), dict):
            return _rejected(operation, response.status, root["data"])
    return ApiError(operation.name, response.status, None, None)


def _plain(response: HttpResponse) -> dict[str, Any]:
    text = _body_text(response)
    try:
        value = json.loads(text) if text else {}
    except ValueError:
        return {"text": text}
    return value if isinstance(value, dict) else {"value": value}


def _body_text(response: HttpResponse) -> str:
    return response.body.decode("utf-8", errors="replace")


def _text(value: Any) -> str:
    if isinstance(value, bool):
        return "true" if value else "false"
    return str(value)
