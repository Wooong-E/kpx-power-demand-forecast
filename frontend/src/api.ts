import type { DemandForecastResponse } from "./types";

const API_BASE = import.meta.env.VITE_API_BASE ?? "http://localhost:8000";

export async function fetchDemandForecast(): Promise<DemandForecastResponse> {
  const res = await fetch(`${API_BASE}/api/demand/forecast`);
  if (!res.ok) {
    throw new Error(`forecast request failed: ${res.status}`);
  }
  return res.json();
}
