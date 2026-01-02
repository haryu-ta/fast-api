from pydantic import BaseModel, ConfigDict, Field


class UserCreateRequest(BaseModel):
    username: str = Field(..., examples=["itamura.ryohei@mail.com"])
    password: str = Field(..., examples=["password"])


class UserResponse(BaseModel):
    id: int = Field(..., examples=[1])
    username: str = Field(..., examples=["itamura.ryohei@mail.com"])

    model_config = ConfigDict(from_attributes=True)
