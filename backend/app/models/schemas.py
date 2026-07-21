from datetime import datetime

from pydantic import BaseModel


class HourlyDemandPoint(BaseModel):
    timestamp: datetime
    actual_mw: float | None = None
    predicted_mw: float | None = None


class DemandForecastResponse(BaseModel):
    generated_at: datetime
    points: list[HourlyDemandPoint]
