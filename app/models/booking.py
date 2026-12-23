from app.database.base import Base
from sqlalchemy.orm import mapped_column, Mapped, relationship
from sqlalchemy import Uuid, DateTime, func, String, Boolean, Enum, Text, ForeignKey
import uuid, enum
from datetime import datetime
from app.models.specialist import Specialist
from app.models.service import Service
from app.models.user import User

class Status(str, enum.Enum):
    PENDING = "PENDING"
    CONFIRMED = "CONFIRMED"
    CANCELLED = "CANCELLED"
    COMPLETED = "COMPLETED"
    REJECTED = "REJECTED"
    
class Booking(Base):
    __tablename__="bookings"
    id : Mapped[uuid.UUID] = mapped_column(
        Uuid, primary_key=True, default=uuid.uuid4
    )
    created_at : Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now()
    )
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), 
        server_default=func.now(), 
        onupdate=func.now()
    )
    comment : Mapped[str | None] = mapped_column(Text, nullable=True)
    status : Mapped[Status] = mapped_column(
        Enum(Status, name="booking_status"), default=Status.PENDING, nullable=False
    )
    start_at : Mapped[datetime] = mapped_column(DateTime(timezone=True))
    end_at : Mapped[datetime] = mapped_column(DateTime(timezone=True))

    specialist_id : Mapped[uuid.UUID] = mapped_column(
        ForeignKey("specialists.id"), nullable=False
    ) 
    specialist : Mapped[Specialist] = relationship(
        back_populates="booking"
    )
    service_id : Mapped[uuid.UUID] = mapped_column(
        ForeignKey("services.id"), nullable=False
    )
    service : Mapped[Service] = relationship(
        back_populates="booking"
    )
    customer_id : Mapped[uuid.UUID] = mapped_column(
        ForeignKey("users.id"), nullable=False
    )
    customer : Mapped[User] = relationship(
        back_populates="booking"
    )

