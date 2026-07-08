import json
from pathlib import Path
from typing import Any

from app.eia_client import get_from_eia
from app.utils.eia_query_builder import build_eia_data_params
from app.utils.metadata_parser import (
    parse_child_routes,
    parse_facet_values,
    parse_metadata,
)


PETROLEUM_SECTIONS = [
    {
        "id": "sum",
        "route": "petroleum/sum",
        "title": "Summary",
    },
    {
        "id": "pri",
        "route": "petroleum/pri",
        "title": "Prices",
    },
    {
        "id": "crd",
        "route": "petroleum/crd",
        "title": "Crude reserves and production",
    },
    {
        "id": "cons",
        "route": "petroleum/cons",
        "title": "Consumption and sales",
    },
    {
        "id": "pnp",
        "route": "petroleum/pnp",
        "title": "Refining and processing",
    },
    {
        "id": "move",
        "route": "petroleum/move",
        "title": "Imports, exports and movements",
    },
    {
        "id": "stoc",
        "route": "petroleum/stoc",
        "title": "Stocks",
    },
]


def get_sections() -> list[dict[str, str]]:
    return PETROLEUM_SECTIONS


def get_saved_routes() -> list[dict[str, Any]]:
    path = Path("data/petroleum_routes.json")

    if not path.exists():
        return []

    return json.loads(path.read_text(encoding="utf-8"))


def get_children(route: str) -> dict[str, Any]:
    metadata = get_from_eia(route)
    children = parse_child_routes(route, metadata)

    return {
        "route": route,
        "count": len(children),
        "children": children,
    }


def get_endpoint_metadata(route: str) -> dict[str, Any]:
    metadata = get_from_eia(route)
    return parse_metadata(route, metadata)


def get_facet_values(route: str, facet: str) -> dict[str, Any]:
    metadata = get_from_eia(f"{route}/facet/{facet}")
    return parse_facet_values(route, facet, metadata)


def get_dataset_data(
    route: str,
    frequency: str | None,
    data_columns: list[str],
    start: str | None,
    end: str | None,
    sort_column: str,
    sort_direction: str,
    offset: int,
    length: int,
    facets: dict[str, list[str]] | None,
) -> dict[str, Any]:
    params = build_eia_data_params(
        frequency=frequency,
        data_columns=data_columns,
        start=start,
        end=end,
        sort_column=sort_column,
        sort_direction=sort_direction,
        offset=offset,
        length=length,
        facets=facets,
    )

    raw = get_from_eia(f"{route}/data", params=params)

    response = raw.get("response", {})
    rows = response.get("data", [])

    return {
        "route": route,
        "frequency": response.get("frequency", frequency),
        "dateFormat": response.get("dateFormat"),
        "total": response.get("total"),
        "count": len(rows),
        "data": rows,
    }