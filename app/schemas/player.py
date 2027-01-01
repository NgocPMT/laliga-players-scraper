from datetime import date

from pydantic import BaseModel, Field

from app.models.player import Position


class PlayerItem(BaseModel):
    person_id: int
    name: str = Field(max_length=120)
    nickname: str | None = Field(default=None, max_length=80)
    date_of_birth: date | None = None
    place_of_birth: str | None = Field(default=None, max_length=100)
    height: int | None = None
    weight: int | None = None
    country: str = Field(max_length=10)
    slug: str = Field(max_length=130)
    photos: list[dict[str, str]] = Field(default_factory=list)
    team: str = Field(max_length=130)
    team_slug: str = Field(max_length=80)
    shirt_number: int | None = Field(default=None, ge=1, le=99)
    position: Position
