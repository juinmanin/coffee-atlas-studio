import json

from fastapi import HTTPException
from openai import OpenAI
from sqlalchemy.orm import Session

from app.config import get_settings
from app.models.character import Character
from app.models.world import World


def _build_prompt(world: World, characters: list[Character]) -> str:
    character_payload = [
        {
            "char_id": c.char_id,
            "display_name_ko": c.display_name_ko,
            "display_name_en": c.display_name_en,
            "visual_anchors": c.visual_anchors or [],
            "emotional_core": c.emotional_core or {},
        }
        for c in characters
    ]
    return (
        "You are creating a serialized cafe novel music/video episode package. "
        "Return valid JSON only with keys: title_ko,title_en,story_ko,emotion_breakdown,music_design,"
        "flow_music_prompt,flow_video_prompt,image_prompts,youtube_package,ai_attribution.\n"
        f"WORLD: {json.dumps({'title': world.title, 'premise': world.premise, 'permanent_rules': world.permanent_rules or [], 'prohibited_motifs': world.prohibited_motifs or [], 'canon_version': world.canon_version}, ensure_ascii=False)}\n"
        f"CHARACTERS: {json.dumps(character_payload, ensure_ascii=False)}"
    )


def generate_episode_plan(world_id: str, character_ids: list[str], db: Session) -> dict:
    settings = get_settings()
    world = db.get(World, world_id)
    if not world:
        raise HTTPException(status_code=404, detail="World not found")

    characters = (
        db.query(Character)
        .filter(Character.world_id == world_id, Character.char_id.in_(character_ids))
        .all()
        if character_ids
        else db.query(Character).filter(Character.world_id == world_id).all()
    )

    prompt = _build_prompt(world, characters)
    client = OpenAI(api_key=settings.openai_api_key, timeout=30.0)

    try:
        response = client.chat.completions.create(
            model=settings.openai_model,
            temperature=0.7,
            response_format={"type": "json_object"},
            messages=[
                {"role": "system", "content": "You generate safe, structured production JSON."},
                {"role": "user", "content": prompt},
            ],
        )
        content = response.choices[0].message.content or "{}"
        parsed = json.loads(content)
        return {
            "title_ko": parsed.get("title_ko", ""),
            "title_en": parsed.get("title_en", ""),
            "story_ko": parsed.get("story_ko", ""),
            "emotion_breakdown": parsed.get("emotion_breakdown", {}),
            "music_design": parsed.get("music_design", {}),
            "flow_music_prompt": parsed.get("flow_music_prompt", ""),
            "flow_video_prompt": parsed.get("flow_video_prompt", ""),
            "image_prompts": parsed.get("image_prompts", []),
            "youtube_package": parsed.get(
                "youtube_package",
                {
                    "title": "",
                    "description_ko": "",
                    "description_en": "",
                    "tags": [],
                    "chapters": [{"timestamp": "0:00", "title": "Intro"}],
                },
            ),
            "ai_attribution": parsed.get("ai_attribution", {}),
        }
    except Exception as exc:
        raise HTTPException(status_code=502, detail=f"OpenAI generation failed: {exc}") from exc
