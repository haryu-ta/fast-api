from typing import Optional

from fastapi import HTTPException
from app.model.request_player import PlayerResponse, PlayerUpdateRequest
from app.model.request_player import PlayerCreateRequest
from app.models import Player
from app.repositories.player_repository import PlayerRepository


class PlayerService:

    def __init__(self, repo: PlayerRepository):
        self.repo = repo

    # 全選手情報を取得するメソッド
    def get_all_players(self, order: str = "asc") -> list[PlayerResponse]:
        players = self.repo.get_all_players(order)
        return players

    # 特定選手情報を取得するメソッド
    def get_player_by_id(self, id: int) -> Optional[PlayerResponse]:
        player = self.repo.get_player_by_id(id)
        return player

    def create_player(self, player: PlayerCreateRequest) -> PlayerResponse:
        new_player = Player(**player.model_dump())
        return self.repo.create_player(new_player)

    def update_player(
        self, id: int, player: PlayerUpdateRequest
    ) -> Optional[PlayerResponse]:
        updated_player = player.model_dump(exclude_unset=True)
        player = self.repo.update_player(
            id,
            # updated_player,
            Player(**player.model_dump()),
        )
        if player is None:
            raise HTTPException(status_code=404, detail="Player not found")
        return player
