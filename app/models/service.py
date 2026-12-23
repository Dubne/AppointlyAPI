from app.database.base import Base
from sqlalchemy.orm import mapped_column, Mapped, relationship
from sqlalchemy import Uuid, DateTime, func, String, Boolean, ForeignKey, Text, Integer, Numeric
import uuid
from decimal import Decimal
from datetime import datetime
from app.models.user import User
from app.models.specialist import Specialist
from app.models.business import Business
from app.models.specialist_services import specialist_services
from app.models.booking import Booking
class Service(Base):
    __tablename__="services"
    id : Mapped[uuid.UUID] = mapped_column(Uuid, default=uuid.uuid4, primary_key=True)
    name : Mapped[str] = mapped_column(String(100), nullable=False)
    description : Mapped[str | None] = mapped_column(Text, nullable=True)
    duration_minutes : Mapped[int] = mapped_column(Integer, nullable=False)
    price : Mapped[Decimal] = mapped_column(Numeric(10, 2), nullable=False)
    is_active : Mapped[bool] = mapped_column(Boolean,default=True, nullable=False)
    created_at : Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now()
    )
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), 
        server_default=func.now(), 
        onupdate=func.now()
    )
    business_id : Mapped[uuid.UUID | None] = mapped_column(ForeignKey("businesses.id"), nullable=True)
    business: Mapped[Business | None] = relationship(
        back_populates="services"
    )
    specialists : Mapped[list[Specialist]] = relationship(
        back_populates="services",
        secondary=specialist_services
    )
    creator_id: Mapped[uuid.UUID] = mapped_column(
        ForeignKey("users.id"),
        nullable=False 
    )
    creator: Mapped[User] = relationship(
        back_populates="created_services"
    )
    bookings: Mapped[list[Booking]] = relationship(
        back_populates="service"
    )