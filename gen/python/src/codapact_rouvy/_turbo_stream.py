"""Decoder for turbo-stream, the format ROUVY's website answers data requests in.

The site is a React Router app: every page is also served as ``<path>.data``, encoded with
https://github.com/jacob-ebey/turbo-stream (v2). The first line is a JSON array with every
value of the answer, and containers refer to values by index. Later lines (``P<id>:`` and
``E<id>:``) settle promises and append their own values to the same index space.

The result holds only JSON values: dates become ISO 8601 strings, numbers JSON cannot hold
become ``None``, and undefined object fields are left out.
"""

from __future__ import annotations

import json
import math
from dataclasses import dataclass
from datetime import UTC, datetime
from typing import Any, Final

UNDEFINED: Final = object()
_CONSTANTS: Final[dict[int, Any]] = {
    -1: None,  # array hole
    -2: None,  # NaN
    -3: None,  # -Infinity
    -4: 0,  # -0
    -5: None,
    -6: None,  # Infinity
    -7: UNDEFINED,
}


class TurboStreamError(ValueError):
    """The body is not valid turbo-stream."""


@dataclass(frozen=True, slots=True)
class Tagged:
    """A typed value with no JSON equivalent, such as a redirect or an error answer."""

    tag: str
    args: tuple[Any, ...]


def decode(text: str) -> Any:
    """Return the root value of one complete turbo-stream body."""
    return _Decoder().decode(text)


class _Decoder:
    def __init__(self) -> None:
        self._values: list[Any] = []
        self._done: dict[int, Any] = {}
        self._promises: dict[int, int] = {}

    def decode(self, text: str) -> Any:
        lines = [line for line in text.split("\n") if line.strip()]
        if not lines:
            raise TurboStreamError("the body is empty")
        root = self._append(_json(lines[0]))
        for line in lines[1:]:
            self._settle(line)
        try:
            return _defined(self._value(root))
        except RecursionError:
            raise TurboStreamError("the body is nested too deeply") from None

    def _append(self, chunk: Any) -> int:
        if _is_index(chunk):
            return chunk
        if not isinstance(chunk, list) or not chunk:
            raise TurboStreamError("a chunk must be a non-empty array or an index")
        start = len(self._values)
        self._values.extend(chunk)
        return start

    def _settle(self, line: str) -> None:
        kind, colon, rest = line.partition(":")
        if not colon or kind[:1] not in {"P", "E"} or not kind[1:].isdigit():
            raise TurboStreamError("a line has an unknown prefix")
        index = self._append(_json(rest))
        if kind[0] == "P":  # a rejected promise stays undefined
            self._promises[int(kind[1:])] = index

    def _value(self, index: int) -> Any:
        if index < 0:
            if index not in _CONSTANTS:
                raise TurboStreamError(f"unknown constant {index}")
            return _CONSTANTS[index]
        if index in self._done:
            return self._done[index]
        if index >= len(self._values):
            raise TurboStreamError(f"reference {index} is out of range")
        raw = self._values[index]
        if isinstance(raw, dict):
            return self._object(index, raw)
        if isinstance(raw, list):
            if raw and isinstance(raw[0], str):
                value = self._tagged(raw[0], raw[1:])
                self._done[index] = value
                return value
            items: list[Any] = []
            self._done[index] = items
            items.extend(self._item(item) for item in raw)
            return items
        self._done[index] = raw
        return raw

    def _item(self, reference: Any) -> Any:
        return _defined(self._value(_reference(reference)))

    def _object(self, index: int, raw: dict[str, Any]) -> dict[str, Any]:
        result: dict[str, Any] = {}
        self._done[index] = result
        for key, item in raw.items():
            name = self._value(_reference(key.removeprefix("_")))
            value = self._value(_reference(item))
            if value is not UNDEFINED:
                result[str(name)] = value
        return result

    def _tagged(self, tag: str, args: list[Any]) -> Any:
        match tag:
            case "D":
                return _date(args[0] if args else None)
            case "P":
                found = self._promises.get(_reference(args[0])) if args else None
                return UNDEFINED if found is None else self._value(found)
            case "Z":
                return self._value(_reference(args[0])) if args else None
            case "S":
                return [self._item(item) for item in args]
            case "M" | "N":
                pairs = zip(args[::2], args[1::2], strict=False)
                return {str(self._item(k)): self._item(v) for k, v in pairs}
            case "U" | "B" | "Y":  # URL, bigint, symbol: their text
                return str(args[0]) if args else None
            case "R" | "E":  # regular expression, error: literal arguments
                return Tagged(tag, tuple(args))
            case _:
                return Tagged(tag, tuple(self._item(item) for item in args))


def _json(text: str) -> Any:
    try:
        return json.loads(text)
    except ValueError:
        raise TurboStreamError("a line is not valid JSON") from None


def _defined(value: Any) -> Any:
    return None if value is UNDEFINED else value


def _is_index(value: Any) -> bool:
    return isinstance(value, int) and not isinstance(value, bool)


def _reference(raw: Any) -> int:
    if _is_index(raw):
        return raw
    if isinstance(raw, str) and raw.removeprefix("-").isdigit():
        return int(raw)
    raise TurboStreamError("a reference is not an index")


def _date(stamp: Any) -> str | None:
    if not isinstance(stamp, int | float) or isinstance(stamp, bool) or not math.isfinite(stamp):
        return None
    try:
        moment = datetime.fromtimestamp(stamp / 1000, tz=UTC)
    except (OverflowError, OSError, ValueError):
        return None
    return moment.isoformat(timespec="milliseconds").replace("+00:00", "Z")
