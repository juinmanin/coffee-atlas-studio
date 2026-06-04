# ☕ Coffee Atlas Studio OS

세계관 연속성(Canon Continuity)과 플랫폼 유통 규정(Compliance)을 지키는 연재형 카페 소설 음악/영상 자동 생산 시스템입니다.

## 시스템 아키텍처

```text
[Next.js Dashboard]
   ↕ REST API
[FastAPI Backend]
   ├─ PostgreSQL (worlds/characters/episodes)
   ├─ OpenAI (에피소드 기획)
   ├─ Google Flow Music/Video (렌더링, 현재 Mock)
   ├─ YouTube Data API v3 (예약 업로드)
   └─ Distribution API (TuneCore/DistroKid, 현재 Mock 가능)
```

## 빠른 시작 (Docker Compose)

1. 환경변수 파일 생성
   ```bash
   cp .env.example .env
   ```
2. 값 입력 후 실행
   ```bash
   docker compose up --build
   ```
3. 접속
   - Frontend: http://localhost:3000
   - Backend: http://localhost:8000
   - Health: http://localhost:8000/health

## 로컬 개발 환경 설정

### Backend
```bash
cd backend
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

### Frontend
```bash
cd frontend
npm install
npm run dev
```

## 환경변수 설정 가이드

- `.env.example`의 플레이스홀더를 실제 값으로 교체하세요.
- 주요 발급 링크
  - OpenAI API: https://platform.openai.com/api-keys
  - Google Cloud Console(Flow/YouTube): https://console.cloud.google.com/
  - YouTube Data API v3: https://developers.google.com/youtube/v3/getting-started
  - TuneCore: https://www.tunecore.com/
  - DistroKid: https://distrokid.com/

## API 엔드포인트

- Worlds: `/api/v1/worlds` (CRUD)
- Characters: `/api/v1/characters` (CRUD, world 필터)
- Episodes: `/api/v1/episodes`, `/api/v1/episodes/generate`, `/api/v1/episodes/{id}/qa`, `/api/v1/episodes/{id}/approve`
- Webhook: `/api/v1/webhook/trigger-render`, `/api/v1/webhook/youtube-upload`, `/api/v1/webhook/distribute`
- Health: `/health`

## 운영 모드

- **반자동 모드(권장)**: 생성 결과를 QA 후 승인하여 렌더링/배포 실행
- **완전 자동 모드(옵션)**: 토글 ON + Webhook 연동으로 생성~업로드 자동 처리

## 보안 주의사항

1. `.env`, `.env.local` 등 시크릿 파일은 절대 커밋하지 마세요.
2. API 키/토큰/비밀번호는 코드에 하드코딩하지 마세요.
3. 백엔드는 `pydantic-settings`로만 비밀값을 로드합니다.
4. CORS 허용 출처는 `ALLOWED_ORIGINS` 환경변수로만 관리합니다.
5. 민감한 키에 `NEXT_PUBLIC_` 접두사를 사용하지 마세요.
6. YouTube OAuth2 토큰은 환경변수에만 저장하세요.
