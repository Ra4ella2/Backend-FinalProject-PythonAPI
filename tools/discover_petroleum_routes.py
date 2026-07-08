import json
import os
from pathlib import Path
from typing import Any

import requests
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("EIA_API_KEY")
BASE_URL = "https://api.eia.gov/v2"
OUTPUT_FILE = Path("data/petroleum_routes.json")


def fetch_metadata(route: str) -> dict[str, Any] | None:
    url = f"{BASE_URL}/{route.strip('/')}/"

    try:
        response = requests.get(
            url,
            params={"api_key": API_KEY},
            timeout=30,
        )
        response.raise_for_status()
        return response.json()

    except requests.RequestException as error:
        print(f"ERROR {route}: {error}")
        return None


def extract_child_routes(parent_route: str, metadata: dict[str, Any]) -> list[dict[str, Any]]:
    response = metadata.get("response", {})
    routes = response.get("routes", [])

    children = []

    for item in routes:
        route_id = item.get("id")
        name = item.get("name") or item.get("description") or route_id

        if route_id:
            children.append(
                {
                    "id": route_id,
                    "name": name,
                    "description": item.get("description"),
                    "route": f"{parent_route.strip('/')}/{route_id}",
                    "raw": item,
                }
            )

    return children


def is_data_endpoint(metadata: dict[str, Any]) -> bool:
    response = metadata.get("response", {})

    return bool(
        response.get("frequency")
        or response.get("facets")
        or response.get("data")
    )


def discover_routes():
    if not API_KEY:
        raise RuntimeError("EIA_API_KEY is missing")

    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)

    queue = ["petroleum"]
    visited = set()
    discovered = []

    while queue:
        route = queue.pop(0)

        if route in visited:
            continue

        visited.add(route)

        metadata = fetch_metadata(route)

        if not metadata:
            continue

        children = extract_child_routes(route, metadata)

        route_info = {
            "route": route,
            "data_route": f"{route}/data",
            "is_data_endpoint": is_data_endpoint(metadata),
            "children_count": len(children),
            "children": children,
            "metadata_keys": list(metadata.get("response", {}).keys()),
        }

        discovered.append(route_info)

        print(
            f"OK {route} | children: {len(children)} | data endpoint: {route_info['is_data_endpoint']}"
        )

        for child in children:
            child_route = child["route"]

            if child_route not in visited:
                queue.append(child_route)

    OUTPUT_FILE.write_text(
        json.dumps(discovered, indent=2, ensure_ascii=False),
        encoding="utf-8",
    )

    print(f"\nSaved to: {OUTPUT_FILE}")
    print(f"Total routes: {len(discovered)}")


if __name__ == "__main__":
    discover_routes()