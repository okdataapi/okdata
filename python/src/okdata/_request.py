"""Turns an endpoint id and flat params into the HTTP request the contract wants: GET with query
parameters, or POST with a JSON body when a list parameter (ids, keywords) is given to an endpoint
that takes one. view and fields ride along."""
from __future__ import annotations

import re
import warnings
from dataclasses import dataclass, field
from typing import Any, Dict, List, Mapping, Optional, Sequence, Tuple, Union

from ._types import EndpointInfo

_ID = re.compile(r"[a-z0-9_]+(\.[a-z0-9_]+)+")
_FIELD = re.compile(r"[A-Za-z0-9_]+(\.[A-Za-z0-9_]+)*")
VIEWS = ("brief", "compact", "standard", "full")


@dataclass(frozen=True)
class HttpRequest:
    method: str
    path: str
    query: List[Tuple[str, str]] = field(default_factory=list)
    body: Optional[Dict[str, Any]] = None


def path_of_id(endpoint_id: str) -> str:
    """/v1/douyin/search/videos for douyin.search.videos."""
    if not _ID.fullmatch(endpoint_id):
        raise ValueError(f"not an endpoint id: {endpoint_id!r} (ids look like douyin.search.videos)")
    return "/v1/" + endpoint_id.replace(".", "/")


def field_list(fields: Union[str, Sequence[str]]) -> List[str]:
    parts = [f.strip() for f in (fields.split(",") if isinstance(fields, str) else list(fields))]
    parts = [p for p in parts if p]
    if not parts:
        raise ValueError("fields is empty; leave it out to get every field")
    bad = [p for p in parts if not _FIELD.fullmatch(p)]
    if bad:
        raise ValueError(f"fields are dotted names like metrics.likes, not {bad!r}")
    return parts


def _query_value(value: Any) -> str:
    if isinstance(value, bool):
        return "true" if value else "false"
    if isinstance(value, (list, tuple)):
        return ",".join(str(v) for v in value)
    return str(value)


def _is_list(value: Any) -> bool:
    return isinstance(value, (list, tuple))


MAX_PRICE_IGNORED = (
    "max_price is deprecated and ignored: okdata no longer caps the price of one call (since 2026-12-11). "
    "Leave it out; max_spend on pages() and items() caps a run of pages."
)


def warn_if_max_price(params: Mapping[str, Any]) -> None:
    """A DeprecationWarning, pointed at the caller of the public method that calls this, when params has max_price."""
    if params.get("max_price") is not None:
        warnings.warn(MAX_PRICE_IGNORED, DeprecationWarning, stacklevel=3)


def build_request(endpoint_id: str, info: Optional[EndpointInfo], params: Mapping[str, Any]) -> HttpRequest:
    values: Dict[str, Any] = {k: v for k, v in params.items() if v is not None}
    # max_price is left out, never sent: okdata stopped capping a call's price (2026-12-11) and ignores
    # it, so code written for an older SDK keeps working (deprecated; the public methods warn).
    values.pop("max_price", None)
    view = values.pop("view", None)
    fields = values.pop("fields", None)
    if view is not None:
        if view not in VIEWS:
            raise ValueError(f"view must be one of {', '.join(VIEWS)}")
        values["view"] = view
    if fields is not None:
        values["fields"] = field_list(fields)
    path = info.path if info is not None else path_of_id(endpoint_id)
    batch = info is not None and info.post and any(info.params.get(k) == "string[]" and _is_list(v) for k, v in values.items())
    if batch:
        body = {k: list(v) if _is_list(v) else v for k, v in values.items()}
        return HttpRequest("POST", path, [], body)
    return HttpRequest("GET", path, [(k, _query_value(v)) for k, v in values.items()], None)
