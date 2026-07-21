from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.models.schemas import DemandForecastResponse
from app.services.demand_service import get_next_day_forecast

app = FastAPI(title="전력수요 예측 API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/api/demand/forecast", response_model=DemandForecastResponse)
def demand_forecast() -> DemandForecastResponse:
    return get_next_day_forecast()
