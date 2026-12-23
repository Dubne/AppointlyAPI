import uuid
from datetime import datetime

from pydantic import BaseModel, EmailStr, ConfigDict

from app.schemas.user import UserResponse

class BusinessResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id : uuid.UUID
    name : str
    description : str | None 
    phone : str | None
    address : str | None
    email : EmailStr
    is_active : bool
    created_at : datetime
    updated_at : datetime
    owner : UserResponse

class BusinessCreate(BaseModel):
    name : str
    description : str | None = None
    phone : str | None = None
    address : str | None = None
    email : EmailStr

class BusinessUpdate(BaseModel):
    name : str | None = None 
    description : str | None = None
    phone : str | None = None
    address : str | None = None
    email : EmailStr | None = None