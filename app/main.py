from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.routers.petroleum import router as petroleum_router

app = FastAPI(title="EIA Petroleum Dashboard API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(petroleum_router)


@app.get("/")
def root():
    return {
        "message": "EIA Petroleum Dashboard API is running",
    }

#python -m uvicorn app.main:app --reload