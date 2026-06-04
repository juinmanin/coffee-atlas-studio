from datetime import datetime

from fastapi import HTTPException
from google.oauth2.credentials import Credentials
from googleapiclient.discovery import build
from googleapiclient.http import MediaFileUpload
from sqlalchemy.orm import Session

from app.config import get_settings
from app.models.episode import Episode


def get_authenticated_service():
    settings = get_settings()
    if not (settings.youtube_client_id and settings.youtube_client_secret and settings.youtube_refresh_token):
        raise HTTPException(status_code=400, detail="YouTube OAuth settings are not configured")

    credentials = Credentials(
        token=None,
        refresh_token=settings.youtube_refresh_token,
        token_uri="https://oauth2.googleapis.com/token",
        client_id=settings.youtube_client_id,
        client_secret=settings.youtube_client_secret,
        scopes=["https://www.googleapis.com/auth/youtube.upload"],
    )
    return build("youtube", "v3", credentials=credentials)


def _build_description(package: dict) -> str:
    desc_ko = package.get("description_ko", "")
    desc_en = package.get("description_en", "")
    chapters = package.get("chapters", [])
    chapter_lines = [f"{item.get('timestamp', '0:00')} {item.get('title', '')}" for item in chapters]
    return "\n\n".join(filter(None, [desc_ko, desc_en, "\n".join(chapter_lines)]))


def upload_video(episode_id: str, video_file_path: str, scheduled_time: str, db: Session) -> str:
    episode = db.get(Episode, episode_id)
    if not episode:
        raise HTTPException(status_code=404, detail="Episode not found")

    package = episode.youtube_package or {}
    if not isinstance(package, dict):
        package = {}

    service = get_authenticated_service()

    body = {
        "snippet": {
            "title": package.get("title", episode.title_ko),
            "description": _build_description(package),
            "tags": package.get("tags", []),
            "categoryId": "10",
        },
        "status": {
            "privacyStatus": "private",
            "publishAt": datetime.fromisoformat(scheduled_time).astimezone().isoformat(),
            "selfDeclaredMadeForKids": False,
            "madeForKids": False,
        },
    }

    request = service.videos().insert(
        part="snippet,status",
        body=body,
        media_body=MediaFileUpload(video_file_path, chunksize=-1, resumable=True),
    )
    response = request.execute()
    return response.get("id", "")
