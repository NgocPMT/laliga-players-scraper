import uuid
from datetime import UTC, date, datetime
from enum import StrEnum

from sqlalchemy import CheckConstraint, Date, DateTime, Enum, Integer, String, Uuid
from sqlalchemy.dialects.postgresql import JSONB
from sqlalchemy.orm import Mapped, mapped_column

from app.db import Base


class Position(StrEnum):
    GOALKEEPER = "goalkeeper"
    DEFENDER = "defender"
    MIDFIELDER = "midfielder"
    FORWARD = "forward"


class Player(Base):
    __tablename__ = "player"
    __table_args__ = (
        CheckConstraint(
            "shirt_number >= 1 AND shirt_number <= 99",
            name="ck_player_shirt_number_range",
        ),
    )

    id: Mapped[uuid.UUID] = mapped_column(
        Uuid,
        primary_key=True,
        default=uuid.uuid7,
    )
    person_id: Mapped[int] = mapped_column(Integer, unique=True, index=True)
    name: Mapped[str] = mapped_column(String(120))
    nickname: Mapped[str | None] = mapped_column(String(80))
    date_of_birth: Mapped[date | None] = mapped_column(Date)
    place_of_birth: Mapped[str | None] = mapped_column(String(100))
    height: Mapped[int | None] = mapped_column(Integer)
    weight: Mapped[int | None] = mapped_column(Integer)
    country: Mapped[str] = mapped_column(
        String(10)
    )  # ISO 3166-1 alpha-2 ("ES") or ISO 3166-2 ("GB-ENG")
    slug: Mapped[str] = mapped_column(String(130))
    photos: Mapped[list[dict[str, str]]] = mapped_column(JSONB, default=list)
    team: Mapped[str] = mapped_column(String(120))
    team_slug: Mapped[str] = mapped_column(String(80), index=True)
    shirt_number: Mapped[int | None] = mapped_column(Integer)
    position: Mapped[Position] = mapped_column(
        Enum(
            Position,
            name="player_position",
            values_callable=lambda obj: [e.value for e in obj],
        ),
    )
    last_crawl_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), default=lambda: datetime.now(UTC)
    )
