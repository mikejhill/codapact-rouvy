"""Rules every operation in contracts/rouvy.yaml keeps, so each one can really be sent."""

from __future__ import annotations

import re
from importlib.resources import files
from typing import Any

import pytest
from codapact.model.api import CustomBinding, HttpBinding
from codapact.runtime import load_model
from codapact_rouvy._site import MEDIA, build

API = load_model(files("codapact_rouvy").joinpath("_model.json"))
OPTIONS = {"path", "routes", "form", "both", "csv", "json", "encoding", "method", "raw", "bare"}
OPERATIONS = pytest.mark.parametrize("operation", API.operations, ids=lambda o: o.name)


def options(operation: Any) -> dict[str, Any]:
    binding = operation.binding(CustomBinding)
    assert binding is not None
    assert binding.protocol == "rouvy-site"
    return dict(binding.options or {})


@OPERATIONS
def test_options_are_known(operation: Any) -> None:
    given = options(operation)
    assert set(given) <= OPTIONS
    assert given.get("encoding", "form") in MEDIA
    names = {p.wire_name for p in operation.binding(HttpBinding).params}
    assert set(given.get("both", ())) <= names


@OPERATIONS
def test_every_path_placeholder_is_filled(operation: Any) -> None:
    http = operation.binding(HttpBinding)
    arguments = {p.param: {} if p.location == "body" else "x" for p in http.params}
    request = build("https://riders.rouvy.com", operation, options(operation), arguments)
    assert "{" not in request.url
    assert re.match(r"https://riders\.rouvy\.com/[^?]+", request.url)


@OPERATIONS
def test_only_reads_are_marked_as_reads(operation: Any) -> None:
    method = operation.binding(HttpBinding).method
    given = options(operation)
    assert operation.read_only == (method == "GET")
    if "routes" in given or given.get("raw"):
        assert operation.read_only
    if operation.read_only:
        assert "intent" not in given.get("form", {})


@OPERATIONS
def test_every_operation_is_described_and_needs_the_sign_in(operation: Any) -> None:
    assert operation.summary.endswith(".")
    assert not operation.auth.anonymous_allowed
