from typing import Any


def parse_child_routes(parent_route: str, metadata: dict[str, Any]) -> list[dict[str, Any]]:
    response = metadata.get("response", {})
    routes = response.get("routes", [])

    result = []

    for item in routes:
        route_id = item.get("id")
        name = item.get("name") or item.get("description") or route_id

        if not route_id:
            continue

        result.append(
            {
                "id": route_id,
                "name": name,
                "description": item.get("description"),
                "route": f"{parent_route.strip('/')}/{route_id}",
                "raw": item,
            }
        )

    return result


def parse_metadata(route: str, metadata: dict[str, Any]) -> dict[str, Any]:
    response = metadata.get("response", {})

    data_obj = response.get("data", {})
    data_columns = []

    if isinstance(data_obj, dict):
        for key, value in data_obj.items():
            data_columns.append(
                {
                    "id": key,
                    "alias": value.get("alias") if isinstance(value, dict) else key,
                    "units": value.get("units") if isinstance(value, dict) else None,
                    "raw": value,
                }
            )

    return {
        "route": route,
        "id": response.get("id"),
        "name": response.get("name"),
        "description": response.get("description"),
        "frequency": response.get("frequency", []),
        "facets": response.get("facets", []),
        "dataColumns": data_columns,
        "startPeriod": response.get("startPeriod"),
        "endPeriod": response.get("endPeriod"),
        "defaultDateFormat": response.get("defaultDateFormat"),
        "raw": metadata,
    }


def parse_facet_values(route: str, facet: str, metadata: dict[str, Any]) -> dict[str, Any]:
    response = metadata.get("response", {})

    return {
        "route": route,
        "facet": facet,
        "totalFacets": response.get("totalFacets"),
        "values": response.get("facets", []),
        "raw": metadata,
    }