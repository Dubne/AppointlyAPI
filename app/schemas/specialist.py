import uuid
from datetime import datetime

from pydantic import BaseModel, EmailStr, ConfigDict

from app.schemas.user import UserShortResponse
from app.models.user import Role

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
    bio: str | None = None

class SpecialistUpdate(BaseModel):
    bio: str | None = None