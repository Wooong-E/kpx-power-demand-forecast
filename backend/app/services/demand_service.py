import math
import random
from datetime import datetime, timedelta, timezone

from app.core.config import settings
from app.models.schemas import DemandForecastResponse, HourlyDemandPoint


def _mock_daily_curve(base_mw: float = 65000) -> list[HourlyDemandPoint]:
    """Placeholder demand curve until the real KPX client + trained model land."""
    now = datetime.now(timezone.utc).replace(minute=0, second=0, microsecond=0)
    points = []
    for h in range(24):
        ts = now + timedelta(hours=h)
        daily_shape = math.sin((h - 6) / 24 * 2 * math.pi) * 8000
        noise = random.uniform(-500, 500)
        predicted = base_mw + daily_shape + noise
        points.append(HourlyDemandPoint(timestamp=ts, predicted_mw=round(predicted, 1)))
    return points


def get_next_day_forecast() -> DemandForecastResponse:
    if not settings.kpx_api_key:
        # No API key configured yet: serve mock data so the frontend has something to render.
        return DemandForecastResponse(
            generated_at=datetime.now(timezone.utc),
            points=_mock_daily_curve(),
        )

    # TODO: replace with real KPX EPSIS data fetch + trained model inference
    # once app/services/kpx_client.py is implemented.
    raise NotImplementedError("Real forecast pipeline not implemented yet")
