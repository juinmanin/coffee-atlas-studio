import httpx
from fastapi import HTTPException
from sqlalchemy.orm import Session

from app.config import get_settings
from app.models.episode import Episode


def send_to_distributor(episode_id: str, audio_file_path: str, db: Session) -> dict:
    episode = db.get(Episode, episode_id)
    if not episode:
        raise HTTPException(status_code=404, detail="Episode not found")

    metadata = {
        "release_id": episode.album_id or episode.episode_id,
        "track_id": episode.episode_id,
        "title": {"ko": episode.title_ko, "en": episode.title_en or ""},
        "audio_file_path": audio_file_path,
        "ddex_compliant": True,
    }

    settings = get_settings()
    if not (settings.distribution_api_key and settings.distribution_api_url):
        return {"status": "mock_success", "message": "Distribution API not configured", "payload": metadata}

    headers = {"x-api-key": settings.distribution_api_key}
    try:
        with httpx.Client(timeout=30.0) as client:
            response = client.post(
                f"{settings.distribution_api_url.rstrip('/')}/releases",
                headers=headers,
                json=metadata,
            )
            response.raise_for_status()
            return response.json()
    except httpx.HTTPError as exc:
        raise HTTPException(status_code=502, detail=f"Distribution request failed: {exc}") from exc
