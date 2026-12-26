from app.database.base import Base
from sqlalchemy.orm import mapped_column, Mapped, relationship
from sqlalchemy import Uuid, Boolean, ForeignKey, Text, DateTime, func
import uuid
from app.models.business_specialists import business_specialists
from app.models.specialist_services import specialist_services
from datetime import datetime

class Specialist(Base):
    __tablename__ = "specialists"

    id : Mapped[uuid.UUID] = mapped_column(
        Uuid, primary_key=True, default=uuid.uuid4
    )
    user_id : Mapped[uuid.UUID] = mapped_column(
        ForeignKey("users.id"),
        unique=True,
        nullable=False 
    )
    bio : Mapped[str | None] = mapped_column(
        Text, nullable=True
    )
    created_at : Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now()
    )
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), 
        server_default=func.now(), 
        onupdate=func.now()
    )
    is_active : Mapped[bool] = mapped_column(Boolean,default=True, nullable=False)
    user: Mapped["User"] = relationship(
        "User",
        back_populates="specialist_profile"
    )
    businesses : Mapped[list["Business"]] =  relationship(
        "Business",
        back_populates="specialists",
        secondary=business_specialists
    )
    services : Mapped[list["Service"]] = relationship(
        "Service",
        back_populates="specialists",
        secondary=specialist_services
    )
    bookings: Mapped[list["Booking"]] = relationship(
        "Booking",
        back_populates="specialist"
    )