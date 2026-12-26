from sqlalchemy.ext.asyncio import AsyncSession

import uuid
from app.crud import specialist as specialist_crud
from app.schemas.specialist import SpecialistCreate, SpecialistUpdate
from app.models.specialist import Specialist
from app.core.exception import SpecialistNotFound, UserNotFound, SpecialistAlreadyExists, InvalidUserRole
from app.crud import users as user_crud
from app.models.user import Role

async def create_specialist_service(session: AsyncSession, specialist_data: SpecialistCreate, user_id: uuid.UUID)-> Specialist:

    user = await user_crud.get_user_by_id(session, user_id)
    if not user:
        raise UserNotFound()


    specialist = await specialist_crud.get_specialist_by_user_id(session, user_id)
    if specialist:
        raise SpecialistAlreadyExists()

    if user.role != Role.SPECIALIST:
        raise InvalidUserRole()
    
    data = specialist_data.model_dump()
    data["user_id"] = user_id

    specialist = await specialist_crud.create_specialist(session=session, specialist_data=data)
    return specialist

async def get_specialist(
    session: AsyncSession,
    specialist_id: uuid.UUID
) -> Specialist:
    specialist = await specialist_crud.get_specialist_by_id(session, specialist_id)
    if not specialist:
        raise SpecialistNotFound()
    return specialist

async def update_specialist(
    session: AsyncSession,
    update_data: SpecialistUpdate,
    specialist_id : uuid.UUID
) -> Specialist:

    specialist = await specialist_crud.get_specialist_by_id(
        session, specialist_id
    )

    if not specialist:
        raise SpecialistNotFound()
    
    update_data_dict = update_data.model_dump(exclude_unset=True)
    specialist = await specialist_crud.update_specialist(session, update_data_dict, specialist)
    return specialist

async def delete_specialist(session: AsyncSession, specialist_id: uuid.UUID)->None:
    specialist = await specialist_crud.get_specialist_by_id(session, specialist_id)
    if not specialist:
        raise SpecialistNotFound() 
    await specialist_crud.delete_specialist(session, specialist)