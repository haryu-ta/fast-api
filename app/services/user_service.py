from app.model.request_user import UserCreateRequest, UserResponse
from app.models import User
from app.repositories.user_repository import UserRepository
from app.utils.util import hash_password_bcrypt


class UserService:

    def __init__(self, repository: UserRepository):
        self.repository = repository

    def get_users(self) -> list[UserResponse]:
        return self.repository.get_all_users()

    def create_user(self, user: UserCreateRequest) -> UserResponse:
        hashed_password = hash_password_bcrypt(user.password)
        new_user = User(**user.model_dump())
        new_user.password = hashed_password
        return self.repository.create_user(new_user)
