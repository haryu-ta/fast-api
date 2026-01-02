from sqlalchemy import select
from app.model.request_user import UserResponse
from app.models import User


class UserRepository:

    def __init__(self, db):
        self.db = db

    def get_all_users(self) -> list[UserResponse]:
        return self.db.execute(select(User)).scalars().all()

    def create_user(self, user: User) -> User:
        self.db.add(user)
        self.db.commit()
        self.db.refresh(user)
        return user

    def find_user(self, username: str) -> User | None:
        return self.db.execute(
            select(User).where(User.username == username)
        ).scalar_one_or_none()
