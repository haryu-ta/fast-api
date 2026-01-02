from typing import List
from fastapi import APIRouter, Depends

from app.api.dependecies import get_user_service
from app.model.request_user import UserCreateRequest, UserResponse
from app.services.user_service import UserService


router = APIRouter(prefix="/user", tags=["user"])


@router.get("", response_model=List[UserResponse])
def read_users(service: UserService = Depends(get_user_service)):
    return service.get_users()


@router.post("", response_model=UserResponse)
def create_user(
    user: UserCreateRequest, service: UserService = Depends(get_user_service)
):
    return service.create_user(user)


# @router.delete("/{id}", status_code=204)
# def delete_user(id: int, service: UserService = Depends(get_user_service)):
#     service.delete_user(id)
