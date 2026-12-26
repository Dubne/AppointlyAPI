import uuid
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from app.models.specialist import Specialist
from app.schemas.specialist import SpecialistCreate, SpecialistUpdate

async def get_specialist_by_id(
    session: AsyncSession,
    specialist_id: uuid.UUID
) -> Specialist | None:
    result = await session.execute(
        select(Specialist).where(Specialist.id == specialist_id)
    )
    return result.scalar_one_or_none()

async def get_specialist_by_user_id(
    session: AsyncSession,
    user_id: uuid.UUID
) -> Specialist | None:
    result = await session.execute(
        select(Specialist).where(Specialist.user_id == user_id)
    )
    return result.scalar_one_or_none()

async def create_specialist(
    session : AsyncSession,
    specialist_data : SpecialistCreate
) -> Specialist:
    specialist = Specialist(**specialist_data.model_dump())
    session.add(specialist)
    await session.flush()

    return specialist

async def update_specialist(
    session : AsyncSession,
    update_data : dict,
    specialist : Specialist
) -> Specialist:
    for field, value in update_data.items():
        setattr(specialist, field, value)
    await session.flush()
    return specialist

async def delete_specialist(
    session : AsyncSession,
    specialist : Specialist
)-> None :
    await session.delete(specialist)
    await session.flush()
    
    