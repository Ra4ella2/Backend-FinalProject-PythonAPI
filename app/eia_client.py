from typing import Any

import requests

from app.config import EIA_API_KEY, EIA_BASE_URL


class EiaApiException(Exception):
    pass


def get_from_eia(route: str, params: dict[str, Any] | None = None) -> dict[str, Any]:
    clean_route = route.strip("/")
    url = f"{EIA_BASE_URL}/{clean_route}/"

    query_params = {
        "api_key": EIA_API_KEY,
        **(params or {}),
    }

    try:
        response = requests.get(url, params=query_params, timeout=30)
    except requests.RequestException as error:
        raise EiaApiException(f"Request to EIA failed: {error}")

    if response.status_code >= 400:
        raise EiaApiException(
            f"EIA returned status {response.status_code}: {response.text}"
        )

    try:
        return response.json()
    except ValueError:
        raise EiaApiException("EIA returned invalid JSON")