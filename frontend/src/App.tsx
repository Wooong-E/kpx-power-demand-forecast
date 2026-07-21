import { useEffect, useState } from "react";
import { fetchDemandForecast } from "./api";
import { DemandChart } from "./components/DemandChart";
import type { DemandForecastResponse } from "./types";
import "./App.css";

function App() {
  const [data, setData] = useState<DemandForecastResponse | null>(null);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    fetchDemandForecast()
      .then(setData)
      .catch((e: Error) => setError(e.message));
  }, []);

  return (
    <main className="dashboard">
      <header>
        <h1>전력수요 예측 대시보드</h1>
        <p className="subtitle">익일 24시간 시간대별 전력수요 예측</p>
      </header>

      <section className="card">
        {error && <p className="error">데이터를 불러오지 못했습니다: {error}</p>}
        {!error && !data && <p className="muted">불러오는 중...</p>}
        {data && <DemandChart points={data.points} />}
      </section>
    </main>
  );
}

export default App;
