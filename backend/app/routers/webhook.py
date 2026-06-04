from pydantic import BaseModel
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database import get_db
from app.services.distribution_service import send_to_distributor
from app.services.youtube_service import upload_video

router = APIRouter(prefix="/api/v1/webhook", tags=["webhook"])


class RenderTriggerRequest(BaseModel):
    episode_id: str


class YouTubeUploadRequest(BaseModel):
    episode_id: str
    video_file_path: str
    scheduled_time: str


class DistributeRequest(BaseModel):
    episode_id: str
    audio_file_path: str


@router.post("/trigger-render")
def trigger_render(payload: RenderTriggerRequest):
    return {
        "episode_id": payload.episode_id,
        "status": "queued",
        "message": "Mock render trigger sent to Google Flow Music/Video API",
    }


@router.post("/youtube-upload")
def youtube_upload(payload: YouTubeUploadRequest, db: Session = Depends(get_db)):
    youtube_video_id = upload_video(payload.episode_id, payload.video_file_path, payload.scheduled_time, db)
    return {"episode_id": payload.episode_id, "youtube_video_id": youtube_video_id}


@router.post("/distribute")
def distribute(payload: DistributeRequest, db: Session = Depends(get_db)):
    result = send_to_distributor(payload.episode_id, payload.audio_file_path, db)
    return {"episode_id": payload.episode_id, "distribution": result}
