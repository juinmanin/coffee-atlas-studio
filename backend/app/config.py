from functools import lru_cache

from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    database_url: str
    openai_api_key: str
    openai_model: str = "gpt-4o"
    google_flow_music_api_key: str = ""
    google_flow_music_api_url: str = ""
    google_flow_video_api_key: str = ""
    google_flow_video_api_url: str = ""
    youtube_api_key: str = ""
    youtube_client_id: str = ""
    youtube_client_secret: str = ""
    youtube_refresh_token: str = ""
    distribution_api_key: str = ""
    distribution_api_url: str = ""
    secret_key: str
    allowed_origins: str = "http://localhost:3000"
    api_host: str = "0.0.0.0"
    api_port: int = 8000

    class Config:
        env_file = ".env"
        case_sensitive = False


@lru_cache()
def get_settings() -> Settings:
    return Settings()
