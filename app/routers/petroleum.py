import json

from fastapi import APIRouter, HTTPException, Query

from app.eia_client import EiaApiException
from app.services.petroleum_service import (
    get_children,
    get_dataset_data,
    get_endpoint_metadata,
    get_facet_values,
    get_saved_routes,
    get_sections,
)

router = APIRouter(prefix="/api/petroleum", tags=["Petroleum"])


@router.get("/sections")
def petroleum_sections():
    return get_sections()


@router.get("/routes")
def petroleum_routes():
    routes = get_saved_routes()

    return {
        "count": len(routes),
        "routes": routes,
    }


@router.get("/children")
def petroleum_children(route: str = Query(..., example="petroleum/pri")):
    try:
        return get_children(route)

    except EiaApiException as error:
        raise HTTPException(status_code=502, detail=str(error))


@router.get("/metadata")
def petroleum_metadata(route: str = Query(..., example="petroleum/sum/b100")):
    try:
        return get_endpoint_metadata(route)

    except EiaApiException as error:
        raise HTTPException(status_code=502, detail=str(error))


@router.get("/facet-values")
def petroleum_facet_values(
    route: str = Query(..., example="petroleum/sum/b100"),
    facet: str = Query(..., example="process"),
):
    try:
        return get_facet_values(route, facet)

    except EiaApiException as error:
        raise HTTPException(status_code=502, detail=str(error))


@router.get("/data")
def petroleum_data(
    route: str = Query(..., example="petroleum/sum/b100"),
    frequency: str | None = Query(default=None, example="monthly"),
    data: list[str] = Query(default=["value"]),
    start: str | None = Query(default=None, example="2009-01"),
    end: str | None = Query(default=None, example="2020-12"),
    sort_column: str = Query(default="period", example="period"),
    sort_direction: str = Query(default="desc", pattern="^(asc|desc)$"),
    offset: int = Query(default=0, ge=0),
    length: int = Query(default=5000, ge=1, le=5000),
    facets: str | None = Query(
        default=None,
        description='JSON string, example: {"process":["YNPB"]}',
    ),
):
    try:
        parsed_facets = json.loads(facets) if facets else None

        return get_dataset_data(
            route=route,
            frequency=frequency,
            data_columns=data,
            start=start,
            end=end,
            sort_column=sort_column,
            sort_direction=sort_direction,
            offset=offset,
            length=length,
            facets=parsed_facets,
        )

    except json.JSONDecodeError:
        raise HTTPException(status_code=400, detail="Invalid facets JSON")

    except EiaApiException as error:
        raise HTTPException(status_code=502, detail=str(error))