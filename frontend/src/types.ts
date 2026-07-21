export interface HourlyDemandPoint {
  timestamp: string;
  actual_mw: number | null;
  predicted_mw: number | null;
}

export interface DemandForecastResponse {
  generated_at: string;
  points: HourlyDemandPoint[];
}
