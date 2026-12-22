from sqlalchemy import Table, Column, ForeignKey
from app.database.base import Base

business_specialists = Table(
    "business_specialists",
    Base.metadata,

    Column(
        "business_id",
        ForeignKey("businesses.id"),
        primary_key=True
    ),

    Column(
        "specialist_id",
        ForeignKey("specialists.id"),
        primary_key=True
    )
)