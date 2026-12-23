import uuid
from datetime import datetime
from pydantic import BaseModel,  ConfigDict, Field

from app.schemas.specialist import SpecialistShortResponse
from app.schemas.service import ServiceShortResponse
from app.schemas.user import UserShortResponse
from app.models.booking import Status

class BookingResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id : uuid.UUID
    created_at : datetime
    updated_at : datetime
    status : Status
    comment : str | None = None
    start_at : datetime
    end_at : datetime
    specialist : SpecialistShortResponse
    customer : UserShortResponse
    service : ServiceShortResponse

class BookingCreate(BaseModel):
    specialist_id: uuid.UUID
    service_id: uuid.UUID
    comment : str | None = Field(default=None, max_length=1000)
    start_at : datetime


class BookingUpdate(BaseModel):
    comment : str | None = Field(default=None, max_length=1000)
    start_at : datetime | None = None
