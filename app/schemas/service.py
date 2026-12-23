import uuid
from datetime import datetime
from decimal import Decimal
from pydantic import BaseModel, EmailStr, ConfigDict

from app.schemas.business import BusinessResponse
from app.schemas.user import UserShortResponse

class ServiceResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id : uuid.UUID
    name : str
    description : str | None 
    is_active : bool
    duration_minutes : int
    price : Decimal
    created_at : datetime
    updated_at : datetime
    creator : UserShortResponse
    business : BusinessResponse | None

class ServiceShortResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    name : str
    description : str | None 
    price : Decimal
    duration_minutes : int

    
class ServiceCreate(BaseModel):
    name : str
    description : str | None = None
    duration_minutes : int
    price : Decimal
    business_id: uuid.UUID | None = None

class ServiceUpdate(BaseModel):
    name : str| None = None
    description : str | None = None
    duration_minutes : int| None = None
    price : Decimal| None = None
