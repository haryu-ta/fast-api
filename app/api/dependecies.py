from fastapi import Depends
from sqlalchemy.orm import Session

from app.database import get_db
from app.repositories.player_repository import PlayerRepository
from app.repositories.user_repository import UserRepository
from app.services.auth_service import AuthService
from app.services.player_service import PlayerService
from app.services.user_service import UserService


def get_player_service(
    db: Session = Depends(get_db),
) -> PlayerService:
    repo = PlayerRepository(db)
    return PlayerService(repo)


def get_user_service(
    db: Session = Depends(get_db),
) -> UserService:
    repository = UserRepository(db)
    return UserService(repository)


def get_auth_service(
    db: Session = Depends(get_db),
) -> AuthService:
    user_repository = UserRepository(db)
    return AuthService(user_repository)
