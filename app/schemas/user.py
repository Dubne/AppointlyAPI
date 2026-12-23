import uuid
from datetime import datetime

from pydantic import BaseModel, EmailStr, ConfigDict

from app.models.user import Role

 
class UserResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: uuid.UUID
    email: EmailStr
    first_name: str
    last_name: str
    phone: str | None
    is_active: bool
    role: Role
    created_at: datetime
    updated_at: datetime

class UserCreate(BaseModel):
    first_name: str
    last_name: str
    email : EmailStr
    phone: str | None = None
    password : str

class UserUpdate(BaseModel):
    first_name: str | None = None
    last_name: str | None = None
    email : EmailStr | None = None
    phone: str | None = None


class UserShortResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: uuid.UUID
    first_name: str
    last_name: str

class UserPsswordUpdate(BaseModel):
    password : str
