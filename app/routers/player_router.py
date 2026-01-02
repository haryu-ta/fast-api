from typing import Literal
from fastapi import APIRouter, Depends, HTTPException, Path, Query, status
from app.api.dependecies import get_player_service
from app.auth.dependencies import get_current_user
from app.services.player_service import PlayerService
from app.model.request_player import (
    PlayerCreateRequest,
    PlayerResponse,
    PlayerUpdateRequest,
)

router = APIRouter(
    prefix="/player", tags=["player"], dependencies=[Depends(get_current_user)]
)


# queryパラムでorderを受け取る
@router.get("/players", response_model=list[PlayerResponse])
async def get_players(
    order: Literal["asc", "desc"], service: PlayerService = Depends(get_player_service)
):
    # print(username)
    players = service.get_all_players(order)
    return players


## クエリパムむの入力チェック
# @router.get("/all")
# async def get_all_players(
#     word: Optional[str] = Query(None, min_length=2, max_length=10)
# ):
#     return {"message": f"Received word: {word}"}


@router.get("/{id}")
async def get_player_by_id(
    id: int = Path(gt=0), service: PlayerService = Depends(get_player_service)
):
    return service.get_player_by_id(id)


@router.post("/", response_model=PlayerResponse, status_code=status.HTTP_201_CREATED)
async def create_player(
    player: PlayerCreateRequest, service: PlayerService = Depends(get_player_service)
):
    return service.create_player(player)


@router.put("/{id}", response_model=PlayerResponse)
async def update_player(
    player: PlayerUpdateRequest,
    service: PlayerService = Depends(get_player_service),
    id: int = Path(ge=1),
):
    # データが存在しない想定
    return service.update_player(id, player)
