from sqlalchemy import Table, Column, ForeignKey
from app.database.base import Base

business_specialists = Table(
    "business_specialist",
    Base.metadata,

    Column(
        "business_id",
        ForeignKey("businesses.id"),
        primary_key=True
    ),

    Column(
        "specialist.id",
        ForeignKey("specialists.id"),
        primary_key=True
    )
)