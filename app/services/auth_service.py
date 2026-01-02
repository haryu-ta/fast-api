from fastapi import HTTPException
from fastapi.security import OAuth2PasswordRequestForm
from app.model.request_auth import SignUpResponse
from app.model.request_user import UserCreateRequest
from app.models import User
from app.repositories.user_repository import UserRepository
from app.utils.jwt_utils import create_access_token
from app.utils.util import hash_password_bcrypt, verify_password_bcrypt


class AuthService:

    def __init__(self, repository: UserRepository):
        self.repository = repository

    def signup(self, form: UserCreateRequest) -> SignUpResponse:
        user = form.username
        password = form.password

        try:
            # パスワードをハッシュ化
            hash_password = hash_password_bcrypt(password)
            new_user = User(username=user, hashed_password=hash_password)

            # DBに登録
            user = self.repository.create_user(new_user)
            return SignUpResponse(id=user.id, username=user.username, status="success")

        except Exception as e:
            print("Exception occurred during signup:", e)
            return SignUpResponse(id=0, username="", status="failed")

    def login(self, form: OAuth2PasswordRequestForm) -> str:
        username = form.username
        password = form.password

        # DBからユーザーを取得
        user = self.repository.find_user(username)

        if not user:
            raise HTTPException(status_code=403, detail="Invalid User")

        # パスワードの検証
        if not verify_password_bcrypt(password, user.password):
            raise HTTPException(status_code=403, detail="Invalid Password")

        # JWTトークンの作成
        token = create_access_token({"sub": user.username, "id": "special_token"})

        return token
