import uuid
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from app.models.user import User
from app.schemas.user import UserCreate, UserUpdate

async def get_user_by_id(
    session: AsyncSession,
    user_id: uuid.UUID
) -> User | None:
    result = await session.execute(
        select(User).where(User.id == user_id)
    )
    return result.scalar_one_or_none()

async def get_user_by_email(
    session: AsyncSession,
    email : str
) -> User | None:
    result = await session.execute(
        select(User).where(User.email == email)
    )
    return result.scalar_one_or_none()

async def create_user(
    session: AsyncSession,
    user_data: UserCreate
) -> User:
    user = User(**user_data)

    session.add(user)
    await session.flush()

    return user

async def update_user(
    session: AsyncSession,
    update_data : UserUpdate,
    user: User
) -> User:
    for field, value in update_data.items():
        setattr(user, field, value)
    await session.flush()
    return user

async def delete_user(
    session: AsyncSession,
    user: User
) -> None:
    await session.delete(user)
    await session.flush()

async def get_users(
    session: AsyncSession,
    offset: int = 0,
    limit: int = 20
) -> list[User]:
    result = await session.execute(
        select(User)
        .offset(offset)
        .limit(limit)
    )

    return list(result.scalars().all())
