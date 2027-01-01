from typing import Any

import scrapy
from scrapy.http import Response, TextResponse

from app.config import settings


class PlayersSpider(scrapy.Spider):
    name = "players"
    start_urls = [
        settings.laliga_teams_endpoint.replace(
            "<subscription-key>", settings.laliga_subscription_key
        )
    ]

    def parse(self, response: Response, /, *args: Any, **kwargs: Any) -> Any:
        if not isinstance(response, TextResponse):
            raise TypeError(f"Expected TextResponse, got {type(response).__name__}")

        data = response.json()
        teams = data["subscription"]["teams"]
        for team in teams:
            team_slug = team["slug"]
            yield response.follow(
                settings.laliga_players_endpoint_template.replace(
                    "<team-slug>", team_slug
                ).replace("<subscription-key>", settings.laliga_subscription_key),
                callback=self.parse_players,
            )

    def parse_players(self, response):
        data = response.json()
        players = data["squads"]
        for player in players:
            if player["position"]["id"] < 5:
                yield player
