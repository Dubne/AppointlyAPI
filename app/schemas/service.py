import uuid
from datetime import datetime
from decimal import Decimal
from pydantic import BaseModel,  ConfigDict, Field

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
    name: str = Field(min_length=2, max_length=100)
    description: str | None = Field(default=None, max_length=2000)
    duration_minutes: int = Field(gt=0, le=1440)
    price: Decimal = Field(ge=0, max_digits=10, decimal_places=2)
    business_id: uuid.UUID | None = None

class ServiceUpdate(BaseModel):
    name : str | None = Field(default=None, min_length=2, max_length=100)
    description : str | None = Field(default=None, max_length=2000)
    duration_minutes : int| None = Field(default=None, gt=0, le=1440)
    price : Decimal| None = Field(default=None, ge=0, max_digits=10, decimal_places=2)
