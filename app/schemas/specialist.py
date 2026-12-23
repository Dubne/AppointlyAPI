import uuid
from datetime import datetime

from pydantic import BaseModel,  ConfigDict, Field

from app.schemas.user import UserShortResponse


class SpecialistResponse(BaseModel):
    model_config=ConfigDict(from_attributes=True)
    id : uuid.UUID
    user : UserShortResponse
    bio: str | None
    is_active: bool
    created_at: datetime
    updated_at: datetime

class SpecialistShortResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    user : UserShortResponse
    bio: str | None 

class SpecialistCreate(BaseModel):
    bio: str | None = Field(default=None, max_length=2000)

class SpecialistUpdate(BaseModel):
    bio: str | None = Field(default=None, max_length=2000)