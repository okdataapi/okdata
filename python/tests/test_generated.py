from __future__ import annotations

import asyncio
import inspect
import re
from importlib import metadata
from typing import Any

from okdata import ALIASES, CATALOG_REVISION, ENDPOINTS, ERROR_CODES, ERRORS, AsyncOkData, OkData, __version__


def _method(client: Any, endpoint_id: str) -> Any:
    node = client
    for part in endpoint_id.split("."):
        node = getattr(node, part, None)
    return node


def _is_async(fn: Any) -> bool:
    """An async method, or a namespace that is also a method (google.search): awaited by calling it."""
    return inspect.iscoroutinefunction(fn) or inspect.iscoroutinefunction(getattr(type(fn), "__call__", None))


def test_every_endpoint_has_a_sync_and_an_async_method() -> None:
    ok = OkData("okd_x", base_url="http://127.0.0.1:9")
    aok = AsyncOkData("okd_x", base_url="http://127.0.0.1:9")
    assert len(ENDPOINTS) > 100
    assert [i for i in ENDPOINTS if not callable(_method(ok, i))] == []
    assert [i for i in ENDPOINTS if not _is_async(_method(aok, i))] == []
    # Every previous id is kept as an alias of a public id, sync and async.
    assert ALIASES and all(public in ENDPOINTS for public in ALIASES.values())
    assert [a for a in ALIASES if not callable(_method(ok, a))] == []
    assert [a for a in ALIASES if not _is_async(_method(aok, a))] == []
    ok.close()
    asyncio.run(aok.aclose())


def test_each_method_names_the_view_its_endpoint_answers_with_when_none_is_given() -> None:
    ok = OkData("okd_x", base_url="http://127.0.0.1:9")
    aok = AsyncOkData("okd_x", base_url="http://127.0.0.1:9")
    line = "Default view: {} (when view is left out)."
    for client in (ok, aok):
        assert line.format("full") in (client.tiktok.metrics.video.__doc__ or "")  # one of a few endpoints
        assert line.format("full") in (client.pinduoduo.search.products.__doc__ or "")  # products
        assert line.format("standard") in (client.douyin.search.videos.__doc__ or "")


def test_table_has_paths_prices_and_the_error_codes() -> None:
    info = ENDPOINTS["douyin.search.videos"]
    assert (info.path, info.list, info.unit) == ("/v1/douyin/search/videos", True, "call")
    assert all(e.path == "/v1/" + i.replace(".", "/") for i, e in ENDPOINTS.items())
    assert re.fullmatch(r"[0-9a-f]{16}", CATALOG_REVISION)
    assert set(ERROR_CODES) == set(ERRORS) and ERRORS["settlement_unknown"] == (500, None, "same_key")


def test_versions_agree() -> None:
    assert metadata.version("okdata") == __version__
