from sqlalchemy.orm import Session
from sqlalchemy import select
from app.models import Player


class PlayerRepository:
    def __init__(self, db: Session):
        self.db = db

    def get_all_players(self, order: str) -> list[Player]:
        # 全データ取得
        query = select(Player)
        if order == "desc":
            query = query.order_by(Player.id.desc())
        else:
            query = query.order_by(Player.id)

        # SQL実行
        return self.db.execute(query).scalars().all()

    def get_player_by_id(self, id: int) -> Player | None:
        # 特定データ取得
        return self.db.get(Player, id)

    def create_player(self, player: Player) -> Player:
        self.db.add(player)
        self.db.commit()
        self.db.refresh(player)
        return player

    def update_player(
        self,
        id: int,
        # player: dict,
        updated_player: Player,
    ) -> Player | None:
        existing_player = self.get_player_by_id(id)
        if not existing_player:
            return None

        # 設定された値のみ更新
        # for key, value in player.items():
        #     if hasattr(existing_player, key):
        #         setattr(existing_player, key, value)
        for key, value in updated_player.__dict__.items():
            if (
                not key.startswith("_")
                and hasattr(existing_player, key)
                and value is not None
            ):
                setattr(existing_player, key, value)

        self.db.commit()
        self.db.refresh(existing_player)
        return existing_player
