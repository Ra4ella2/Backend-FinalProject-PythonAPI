from pydantic import BaseModel


class PetroleumSection(BaseModel):
    id: str
    route: str
    title: str


class RouteChild(BaseModel):
    id: str
    route: str
    name: str | None = None
    description: str | None = None


class FacetValue(BaseModel):
    id: str
    name: str | None = None
    alias: str | None = None