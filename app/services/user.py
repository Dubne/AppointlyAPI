from sqlalchemy.ext.asyncio import AsyncSession

import uuid
from app.crud import users as user_crud
from app.schemas.user import UserCreate, UserUpdate
from app.models.user import User
from app.core.security import hash_password

async def register_user(
    session: AsyncSession,
    user_data: UserCreate
) -> User:
    try:
        existing_user = await user_crud.get_user_by_email(
        session,
        user_data.email
        )

        if existing_user:
            
            raise ValueError("User already exists")
        
        hashed_password = hash_password(user_data.password)
        user_data_dict = user_data.model_dump(exclude={"password"})
        user_data_dict["password_hash"] = hashed_password

        user = await user_crud.create_user(session=session, user_data=user_data_dict)

        await session.commit()

        return user
    except Exception:
        await session.rollback()
        raise

async def get_user(session: AsyncSession, user_id: uuid.UUID)->User:
    
    user = await user_crud.get_user_by_id(session, user_id)
    if user is None:
        raise ValueError("User with this id do not exist")
    return user

async def list_users(session: AsyncSession, offset: int, limit: int)->list[User]:
    return await user_crud.get_users(session, offset, limit)

async def update_user_profile(session: AsyncSession, update_data: UserUpdate, user: User)-> User:
    update_data_dict= update_data.model_dump(exclude_unset=True)
    return await user_crud.update_user(session, update_data_dict, user)

async def deactivate_user(session:AsyncSession, user: User):
    update_data = {"is_active": False}
    return await user_crud.update_user(session, update_data, user)

async def delete_user(
    session: AsyncSession,
    user: User
) -> None:
    await user_crud.delete_user(session, user)

