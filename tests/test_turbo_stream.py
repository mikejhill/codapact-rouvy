"""The decoder for the website's data format (handlers/turbo_stream.py)."""

from __future__ import annotations

import pytest
from codapact_rouvy._turbo_stream import Tagged, TurboStreamError, decode
from wire import Typed, encode


def test_nested_values_survive_the_round_trip() -> None:
    value = {"rides": [{"km": 42.5, "done": True, "note": None}, {}], "name": "Alpe"}
    assert decode(encode(value)) == value


def test_shared_values_are_resolved_by_reference() -> None:
    assert decode('[[1,1],{"_2":3},"id",7]') == [{"id": 7}, {"id": 7}]


def test_undefined_fields_are_left_out_and_nulls_are_kept() -> None:
    assert decode('[{"_1":-7,"_2":-5},"gone","empty"]') == {"empty": None}


@pytest.mark.parametrize(("constant", "expected"), [(-1, None), (-2, None), (-3, None), (-4, 0), (-6, None)])
def test_numbers_json_cannot_hold(constant: int, expected: int | None) -> None:
    assert decode(f"[[{constant}]]") == [expected]


@pytest.mark.parametrize(
    ("body", "expected"),
    [
        ('[["D",1767225600000]]', "2026-01-01T00:00:00.000Z"),
        ('[["D",null]]', None),
        ('[["D",1e300]]', None),
        ('[["S",1,2],"a","b"]', ["a", "b"]),
        ('[["M",1,2],"key","value"]', {"key": "value"}),
        ('[["N",1,2],"key","value"]', {"key": "value"}),
        ('[["U","https://example.com/"]]', "https://example.com/"),
        ('[["B","9007199254740993"]]', "9007199254740993"),
        ('[["Z",1],"again"]', "again"),
        ('[["E","boom","TypeError"]]', Tagged("E", ("boom", "TypeError"))),
    ],
)
def test_typed_values(body: str, expected: object) -> None:
    assert decode(body) == expected


def test_unknown_types_keep_their_name_and_arguments() -> None:
    body = encode(Typed("ErrorResponse", "Not here", 404, None))
    assert decode(body) == Tagged("ErrorResponse", ("Not here", 404, None))


def test_a_later_line_settles_a_promise() -> None:
    assert decode('[{"_1":2},"feed",["P",2]]\nP2:[{"_4":5},"count",3]\n') == {"feed": {"count": 3}}


def test_a_promise_can_settle_to_an_earlier_value() -> None:
    assert decode('[{"_1":2},"feed",["P",2]]\nP2:1\n') == {"feed": "feed"}


@pytest.mark.parametrize("later", ["", 'E2:[["E","failed","Error"]]\n'])
def test_an_unsettled_or_failed_promise_is_left_out(later: str) -> None:
    assert decode('[{"_1":2},"feed",["P",2]]\n' + later) == {}


@pytest.mark.parametrize(
    "body",
    ["", "\n", "<html>", "[]", "{}", "[[9]]", "[[-99]]", '[["S","x"]]', "[1]\nX1:[1]", "[1]\nnonsense", '[{"_x":0}]'],
)
def test_malformed_bodies_are_refused(body: str) -> None:
    with pytest.raises(TurboStreamError):
        decode(body)


def test_very_deep_bodies_are_refused() -> None:
    depth = 100_000
    body = "[" + ",".join(f"[{i + 1}]" for i in range(depth)) + ",1]"
    with pytest.raises(TurboStreamError, match="too deeply"):
        decode(body)
