from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.config import get_settings
from app.routers.characters import router as characters_router
from app.routers.episodes import router as episodes_router
from app.routers.webhook import router as webhook_router
from app.routers.worlds import router as worlds_router

settings = get_settings()

app = FastAPI(title="Coffee Atlas Studio API", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=[origin.strip() for origin in settings.allowed_origins.split(",") if origin.strip()],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(worlds_router)
app.include_router(characters_router)
app.include_router(episodes_router)
app.include_router(webhook_router)


@app.get("/health")
def health_check():
    return {"status": "ok"}
