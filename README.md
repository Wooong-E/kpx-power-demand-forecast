# 한국전력거래소(KPX) 익일 전력수요 예측 프로젝트

공공데이터 기반 시간대별(24시간) 수요예측 모델 + 웹 대시보드.

에너지/발전 공공기관(전산직) 취업 준비용 1인 프로젝트. 한국전력거래소(KPX)가
실무에서 수행하는 익일 전력수급계획 업무를 공개 데이터로 재현한 것으로, KPX의
실제 운영 시스템이 아니라 그 업무 로직을 개인 프로젝트로 구현한 것이다.
공공데이터포털(data.go.kr)의 전력수급 실적 데이터를 활용해 **익일 24시간
시간대별 전력수요**를 예측하고, 웹 대시보드로 시각화한다.

## 구조

```
backend/    FastAPI 백엔드 (데이터 수집, 모델 학습/추론, API 서빙)
frontend/   React(Vite) 대시보드
data/       raw/processed 데이터 (git 미추적)
```

## 진행 상황 (기준일: 2026-07-21)

### 완료
- [x] 백엔드(FastAPI) / 프론트엔드(React+Vite) 뼈대 구성
- [x] `/api/demand/forecast` — 목업(mock) 데이터로 익일 24시간 곡선 반환
- [x] 대시보드에서 차트 렌더링 + 호버 툴팁까지 브라우저 실동작 확인
- [x] 독립 git repo 초기화 + 초기 커밋

### 다음 할 일 (우선순위 순)
1. **[블로커] data.go.kr API 키 발급** — "한국전력거래소_전력수급현황", "기상청_단기예보 조회서비스" 활용신청. 이게 있어야 2번부터 진행 가능.
2. `backend/app/services/kpx_client.py` 작성 — 과거 시간대별 수요 실적 데이터 수집
3. 베이스라인 모델(계절성 통계 모델) → 기온 등 피처를 더한 ML 모델(XGBoost 등) 순으로 고도화
4. `demand_service.get_next_day_forecast()`를 목업 대신 실제 추론 결과로 교체
5. 대시보드에 실적(actual) vs 예측(predicted) 비교, 오차 지표 추가

## 백엔드 실행

```bash
cd backend
python -m venv venv
venv\Scripts\activate        # Windows
pip install -r requirements.txt
copy .env.example .env       # 발급받은 API 키를 여기에 채워넣기
uvicorn app.main:app --reload --port 8000
```

## 프론트엔드 실행

```bash
cd frontend
npm install
npm run dev
```

기본적으로 프론트엔드(`http://localhost:5173`)는 백엔드(`http://localhost:8000`)를
호출한다. 다른 백엔드 주소를 쓰려면 `frontend/.env`에 `VITE_API_BASE`를 설정한다.
