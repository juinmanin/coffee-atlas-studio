"""initial schema

Revision ID: 001_initial_schema
Revises:
Create Date: 2026-06-04
"""

from alembic import op
import sqlalchemy as sa
from sqlalchemy.dialects import postgresql

revision = "001_initial_schema"
down_revision = None
branch_labels = None
depends_on = None


def upgrade() -> None:
    op.create_table(
        "worlds",
        sa.Column("world_id", sa.String(length=50), primary_key=True),
        sa.Column("title", sa.String(length=255), nullable=False),
        sa.Column("premise", sa.Text(), nullable=True),
        sa.Column("permanent_rules", postgresql.ARRAY(sa.Text()), nullable=True),
        sa.Column("prohibited_motifs", postgresql.ARRAY(sa.Text()), nullable=True),
        sa.Column("canon_version", sa.String(length=20), nullable=True, server_default="1.0.0"),
        sa.Column("created_at", sa.DateTime(), nullable=True),
        sa.Column("updated_at", sa.DateTime(), nullable=True),
    )

    op.create_table(
        "characters",
        sa.Column("char_id", sa.String(length=50), primary_key=True),
        sa.Column("world_id", sa.String(length=50), sa.ForeignKey("worlds.world_id"), nullable=False),
        sa.Column("display_name_ko", sa.String(length=100), nullable=True),
        sa.Column("display_name_en", sa.String(length=100), nullable=True),
        sa.Column("visual_anchors", postgresql.ARRAY(sa.Text()), nullable=True),
        sa.Column("emotional_core", postgresql.JSONB(astext_type=sa.Text()), nullable=True),
        sa.Column("created_at", sa.DateTime(), nullable=True),
        sa.Column("updated_at", sa.DateTime(), nullable=True),
    )

    op.create_table(
        "episodes",
        sa.Column("episode_id", sa.String(length=50), primary_key=True),
        sa.Column("album_id", sa.String(length=50), nullable=True),
        sa.Column("track_no", sa.Integer(), nullable=True),
        sa.Column("title_ko", sa.String(length=255), nullable=False),
        sa.Column("title_en", sa.String(length=255), nullable=True),
        sa.Column("world_id", sa.String(length=50), sa.ForeignKey("worlds.world_id"), nullable=True),
        sa.Column("story_ko", sa.Text(), nullable=True),
        sa.Column("emotion_breakdown", postgresql.JSONB(astext_type=sa.Text()), nullable=True),
        sa.Column("music_design", postgresql.JSONB(astext_type=sa.Text()), nullable=True),
        sa.Column("flow_music_prompt", sa.Text(), nullable=True),
        sa.Column("flow_video_prompt", sa.Text(), nullable=True),
        sa.Column("image_prompts", postgresql.ARRAY(sa.Text()), nullable=True),
        sa.Column("youtube_package", postgresql.JSONB(astext_type=sa.Text()), nullable=True),
        sa.Column("ai_attribution", postgresql.JSONB(astext_type=sa.Text()), nullable=True),
        sa.Column("human_contribution_log", postgresql.ARRAY(sa.Text()), nullable=True),
        sa.Column("risk_flags", postgresql.ARRAY(sa.Text()), nullable=True),
        sa.Column("status", sa.String(length=20), nullable=True, server_default="DRAFT"),
        sa.Column("created_at", sa.DateTime(), nullable=True),
        sa.Column("updated_at", sa.DateTime(), nullable=True),
    )


def downgrade() -> None:
    op.drop_table("episodes")
    op.drop_table("characters")
    op.drop_table("worlds")
