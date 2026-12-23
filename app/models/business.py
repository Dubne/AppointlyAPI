from app.database.base import Base
from sqlalchemy.orm import mapped_column, Mapped, relationship
from sqlalchemy import Uuid, DateTime, func, String, Boolean, ForeignKey, Text
import uuid
from datetime import datetime
from app.models.user import User
from app.models.specialist import Specialist
from app.models.service import Service 
from app.models.business_specialists import business_specialists

class Business(Base):
    __tablename__="businesses"
    id : Mapped[uuid.UUID] = mapped_column(Uuid, default=uuid.uuid4, primary_key=True)
    owner_id : Mapped[uuid.UUID] = mapped_column(ForeignKey("users.id"), nullable=False)
    name : Mapped[str] = mapped_column(String(100), nullable=False,)
    description : Mapped[str | None] = mapped_column(Text, nullable=True)
    phone : Mapped[str | None] = mapped_column(String(30),nullable=True)
    is_active : Mapped[bool] = mapped_column(Boolean,default=True, nullable=False)
    email : Mapped[str] = mapped_column(String(255), nullable=False)
    address : Mapped[str | None] = mapped_column(String(255), nullable=True)
    created_at : Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())
    updated_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now())
    owner : Mapped[User] = relationship(
        back_populates="businesses" 
    )
    specialists : Mapped[list[Specialist]] =  relationship(
        back_populates="businesses",
        secondary=business_specialists
    )
    services: Mapped[list[Service]] = relationship(
        back_populates="business"
    )