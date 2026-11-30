# 익일 전력수요 대시보드

익일 24시간 시간대별 전력수요를 조회하고 차트로 비교하는 개인 프로젝트입니다. 현재는 **예시 데이터를 반환하는 API와 대시보드 프로토타입**이 구현돼 있습니다. 공개 실측 데이터 수집, 예측 모델 학습, 예측 오차 평가는 후속 과제입니다.

## 구조

- [backend](backend/) — FastAPI API 및 예시 수요 데이터 생성
- [frontend](frontend/) — React·TypeScript·Vite 대시보드
- [data](data/) — 원본 및 가공 데이터용 디렉터리

## 로컬 실행

별도 터미널에서 백엔드와 프론트엔드를 실행합니다. 예시 데이터를 확인하는 데 외부 API 키는 필요하지 않습니다.

```powershell
cd backend
python -m venv .venv
.\.venv\Scripts\python -m pip install -r requirements.txt
.\.venv\Scripts\python -m uvicorn app.main:app --reload --port 8000
```

```bash
cd frontend
npm ci
npm run dev
```

대시보드는 `http://localhost:5173`에서 열고, API는 `http://localhost:8000/api/demand/forecast`에서 확인할 수 있습니다. API 주소를 변경하려면 프론트엔드에 `VITE_API_BASE`를 설정하세요.
