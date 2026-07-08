from typing import Any


def build_eia_data_params(
    frequency: str | None,
    data_columns: list[str],
    start: str | None = None,
    end: str | None = None,
    sort_column: str = "period",
    sort_direction: str = "desc",
    offset: int = 0,
    length: int = 5000,
    facets: dict[str, list[str]] | None = None,
) -> dict[str, Any]:
    params: dict[str, Any] = {
        "offset": offset,
        "length": length,
        "sort[0][column]": sort_column,
        "sort[0][direction]": sort_direction,
    }

    if frequency:
        params["frequency"] = frequency

    for index, column in enumerate(data_columns):
        params[f"data[{index}]"] = column

    if start:
        params["start"] = start

    if end:
        params["end"] = end

    if facets:
        for facet_name, values in facets.items():
            if not values:
                continue

            eia_key = f"facets[{facet_name}][]"
            params[eia_key] = values

    return params