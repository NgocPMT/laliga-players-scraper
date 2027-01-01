from typing import Any

from pydantic import ValidationError
from scrapy.exceptions import DropItem

from app.schemas.player import PlayerItem


class PlayerTransformPipeline:
    def process_item(self, item: dict[str, Any]):
        try:
            person = item["person"]
            return PlayerItem(
                shirt_number=item.get("shirt_number"),
                person_id=person["id"],
                name=person["name"],
                nickname=person["nickname"],
                date_of_birth=person.get("date_of_birth"),
                place_of_birth=person.get("place_of_birth"),
                height=person.get("height"),
                weight=person.get("weight"),
                country=person["country"]["id"],
                slug=person["slug"],
                position=item["position"]["name"].lower(),
                team=item["team"]["name"],
                team_slug=item["team"]["slug"],
                photos=list((item.get("photos") or {}).values()),
            )
        except (KeyError, AttributeError, TypeError, ValidationError) as exc:
            raise DropItem(f"Invalid player item: {exc}") from exc
