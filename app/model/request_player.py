from enum import Enum
from typing import Optional
from pydantic import BaseModel, ConfigDict, Field


class TitleList(Enum):
    MVP = "MVP"
    HIGHEST_WIN_RATE = "HIGHEST_WIN_RATE"
    LAST_PLACE_AVOIDANCE_RATE = "LAST_PLACE_AVOIDANCE_RATE"


class PlayerCreateRequest(BaseModel):
    name: str = Field(..., min_length=2, max_length=9, examples=["瑞原 明奈"])
    team: str = Field(..., examples=["U-NextPirates"])
    description: Optional[str] = Field(None, max_length=500, examples=["2022年加入"])


class PlayerUpdateRequest(BaseModel):
    name: Optional[str] = Field(
        None, min_length=2, max_length=9, examples=["瑞原 明奈"]
    )
    team: Optional[str] = Field(None, examples=["U-NextPirates"])
    title: Optional[TitleList] = Field(
        None, examples=[TitleList.MVP, TitleList.HIGHEST_WIN_RATE]
    )
    description: Optional[str] = Field(None, max_length=500, examples=["2022年加入"])


class PlayerResponse(BaseModel):
    id: int = Field(..., examples=[2])
    name: str = Field(..., examples=["瑞原 明奈"])
    team: str = Field(..., examples=["U-NextPirates"])
    title: Optional[TitleList] = Field(
        None, examples=[TitleList.MVP, TitleList.HIGHEST_WIN_RATE]
    )
    description: Optional[str] = Field(None, max_length=500, examples=["2022年加入"])
    model_config = ConfigDict(from_attributes=True)
