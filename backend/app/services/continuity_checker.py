import re

from sqlalchemy.orm import Session

from app.models.character import Character
from app.models.episode import Episode
from app.models.world import World


class EpisodeContinuityChecker:
    ARTIST_BLACKLIST = [
        "Taylor Swift",
        "BTS",
        "Beyoncé",
        "Drake",
        "Adele",
        "Ed Sheeran",
        "The Weeknd",
        "Billie Eilish",
        "아이유",
        "방탄소년단",
    ]

    @staticmethod
    def check_visual_anchors(episode: Episode, characters: list[Character]) -> dict:
        prompt_space = " ".join((episode.image_prompts or []) + [episode.flow_video_prompt or ""]).lower()
        total = 0
        missing = 0
        for char in characters:
            for anchor in (char.visual_anchors or []):
                total += 1
                if not re.search(re.escape(anchor.lower()), prompt_space):
                    missing += 1
        if total == 0:
            return {"status": "YELLOW", "message": "No visual anchors to verify"}
        if missing == 0:
            return {"status": "GREEN", "message": "All visual anchors present"}
        if missing < total:
            return {"status": "YELLOW", "message": f"{missing} visual anchors missing"}
        return {"status": "RED", "message": "All visual anchors are missing"}

    @classmethod
    def check_anti_imitation(cls, episode: Episode) -> dict:
        text = " ".join([
            episode.flow_music_prompt or "",
            episode.flow_video_prompt or "",
            " ".join(episode.image_prompts or []),
        ])
        found = [name for name in cls.ARTIST_BLACKLIST if re.search(re.escape(name), text, flags=re.IGNORECASE)]
        if found:
            return {"status": "RED", "message": f"Imitation risk detected: {', '.join(found)}"}
        return {"status": "GREEN", "message": "No imitation risk detected"}

    @staticmethod
    def _to_seconds(timestamp: str) -> int | None:
        if not re.match(r"^\d{1,2}:\d{2}$", timestamp):
            return None
        m, s = timestamp.split(":")
        return int(m) * 60 + int(s)

    @classmethod
    def check_youtube_format(cls, episode: Episode) -> dict:
        package = episode.youtube_package or {}
        title = package.get("title", "") if isinstance(package, dict) else ""
        if len(title) > 100:
            return {"status": "RED", "message": "YouTube title exceeds 100 characters"}

        chapters = package.get("chapters", []) if isinstance(package, dict) else []
        prev = -1
        for chapter in chapters:
            current = cls._to_seconds(chapter.get("timestamp", ""))
            if current is None or current < prev:
                return {"status": "RED", "message": "YouTube chapters must be ascending timestamps"}
            prev = current
        return {"status": "GREEN", "message": "YouTube format valid"}

    @staticmethod
    def check_prohibited_motifs(episode: Episode, world: World) -> dict:
        story = (episode.story_ko or "").lower()
        matches = [motif for motif in (world.prohibited_motifs or []) if motif.lower() in story]
        if matches:
            return {"status": "RED", "message": f"Prohibited motifs found: {', '.join(matches)}"}
        return {"status": "GREEN", "message": "No prohibited motifs found"}

    @classmethod
    def run_all_checks(cls, episode_id: str, db: Session) -> dict:
        episode = db.get(Episode, episode_id)
        if not episode:
            return {"overall": "RED", "checks": {"episode": {"status": "RED", "message": "Episode not found"}}}

        world = db.get(World, episode.world_id) if episode.world_id else None
        characters = db.query(Character).filter(Character.world_id == episode.world_id).all() if episode.world_id else []

        checks = {
            "visual_anchors": cls.check_visual_anchors(episode, characters),
            "anti_imitation": cls.check_anti_imitation(episode),
            "youtube_format": cls.check_youtube_format(episode),
            "prohibited_motifs": cls.check_prohibited_motifs(episode, world) if world else {"status": "YELLOW", "message": "World not found"},
        }

        statuses = [item["status"] for item in checks.values()]
        overall = "RED" if "RED" in statuses else "YELLOW" if "YELLOW" in statuses else "GREEN"
        return {"overall": overall, "checks": checks}
