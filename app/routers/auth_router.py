from typing import Annotated
from fastapi import APIRouter, Depends, Response
from fastapi.security import OAuth2PasswordRequestForm

from app.api.dependecies import get_auth_service
from app.model.request_auth import LoginResponse, SignUpResponse
from app.model.request_user import UserCreateRequest
from app.services.auth_service import AuthService


router = APIRouter(prefix="/auth", tags=["auth"])


@router.post("/signup", response_model=SignUpResponse)
def signup(form: UserCreateRequest, service: AuthService = Depends(get_auth_service)):
    return service.signup(form)


@router.post("/login", response_model=LoginResponse)
def login(
    login_form: Annotated[OAuth2PasswordRequestForm, Depends()],
    response: Response,
    service: AuthService = Depends(get_auth_service),
):

    token = service.login(login_form)
    response.set_cookie(
        key="access_token",
        value=token,
        httponly=True,
        samesite="lax",
        path="/",
    )

    return LoginResponse(status="success")


@router.post("/logout")
def logout(response: Response):
    response.delete_cookie("access_token", path="/")
    return {"status": "success"}
