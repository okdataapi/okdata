"""The bridge waits a slow endpoint's wait_seconds (at most 330 s), every other call 180 s, and its table of slow
endpoints is the Python SDK's generated catalog's, public ids and the ids they had before alike."""
from __future__ import annotations

import re
from pathlib import Path

import pytest

from okdata_mcp._bridge import CALL_TIMEOUT, MAX_CALL_TIMEOUT, call_timeout
from okdata_mcp._waits import WAIT_SECONDS

GENERATED = Path(__file__).resolve().parents[2] / "sdk-python" / "src" / "okdata" / "_generated" / "_endpoints.py"


def test_waits_a_slow_endpoint_as_long_as_the_catalog_says_and_anything_else_180_s() -> None:
    assert call_timeout("call", {"capability": "ai_search.doubao.answers.get", "params": {"query": "q"}}) == 330.0
    assert call_timeout("call", {"capability": " ai_search.deepseek.answers.get "}) == 225.0
    assert call_timeout("call", {"capability": "aliexpress.products.get"}) == CALL_TIMEOUT
    assert call_timeout("call", {"capability": "douyin.search.videos"}) == CALL_TIMEOUT
    assert call_timeout("call", {"capability": 42}) == CALL_TIMEOUT
    assert call_timeout("find", {"capability": "ai_search.doubao.answers.get"}) == CALL_TIMEOUT
    assert call_timeout("call", None) == CALL_TIMEOUT
    assert max(WAIT_SECONDS.values()) <= MAX_CALL_TIMEOUT


def test_knows_every_slow_endpoint_of_the_sdk_catalog() -> None:
    # Read as text: importing the SDK needs its own dependencies, which this package does not have.
    if not GENERATED.is_file():
        pytest.skip("the Python SDK is not next to this package")
    source = GENERATED.read_text(encoding="utf-8")
    wanted = {pid: int(wait) for pid, wait in re.findall(r'^    "([^"]+)": EndpointInfo\(.*, (\d+)\),$', source, re.M)}
    aliases = source[source.index("ALIASES"):]
    wanted.update({old: wanted[new] for old, new in re.findall(r'^    "([^"]+)": "([^"]+)",$', aliases, re.M) if new in wanted})
    assert len(wanted) > 30
    assert WAIT_SECONDS == wanted
