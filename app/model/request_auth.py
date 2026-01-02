from pydantic import BaseModel, Field


class SignUpResponse(BaseModel):
    id: int = Field(..., examples=[1])
    username: str = Field(..., examples=["user@mail.com"])
    status: str = Field(..., examples=["success"])


class LoginResponse(BaseModel):
    status: str = Field(..., examples=["success"])
