from app.database.base import Base
from sqlalchemy.orm import mapped_column, Mapped, relationship
from sqlalchemy import Uuid, DateTime, func, String, Boolean, Enum
import uuid, enum
from datetime import datetime
from app.models.specialist import Specialist
from app.models.business import Business
from app.models.service import Service
from app.models.booking import Booking

class Role(str, enum.Enum):
    CUSTOMER = "CUSTOMER"
    SPECIALIST = "SPECIALIST"
    OWNER = "OWNER"
    ADMIN = "ADMIN"

class User(Base):
    __tablename__ = "users"
    id : Mapped[uuid.UUID] = mapped_column(
        Uuid, primary_key=True, default=uuid.uuid4
    )
    email : Mapped[str] = mapped_column(
        String(255),unique=True, nullable=False
    )
    password_hash : Mapped[str] = mapped_column(String(255),nullable=False)
    first_name : Mapped[str] = mapped_column(String(100),nullable=False)
    last_name : Mapped[str] = mapped_column(String(100),nullable=False)
    phone : Mapped[str | None] = mapped_column(String(30),nullable=True)
    is_active : Mapped[bool] = mapped_column(Boolean,default=True, nullable=False)
    role : Mapped[Role] = mapped_column(
        Enum(Role, name="user_role"), default= Role.CUSTOMER, nullable=False
    )
    created_at : Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now()
    )
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), 
        server_default=func.now(), 
        onupdate=func.now()
    )
    specialist_profile : Mapped[Specialist | None] = relationship(
        back_populates="user"
    )
    bookings : Mapped[list[Booking]] = relationship(
        back_populates="customer"
    )
    businesses: Mapped[list[Business]] = relationship(
        back_populates="owner"
    )   
    created_services: Mapped[list[Service]] = relationship(
        back_populates="creator"
    )
