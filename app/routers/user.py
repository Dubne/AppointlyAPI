import uuid
from fastapi import Query
from fastapi import Query
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.database.connection import get_db
from app.models.user import User
from app.schemas.user import (
    UserCreate,
    UserUpdate,
    UserResponse,
)
from app.services import user as user_service

router = APIRouter(
    prefix="/users",
    tags=["Users"]
)

@router.post("/", response_model=UserResponse, status_code=status.HTTP_201_CREATED)
async def create_user(user_data : UserCreate, session: AsyncSession = Depends(get_db)):
    return await user_service.register_user(session=session, user_data=user_data)

@router.get("/{user_id}", response_model=UserResponse)
async def get_user(user_id: uuid.UUID, session: AsyncSession = Depends(get_db)):
    return await user_service.get_user(session=session, user_id=user_id)

@router.get("/", response_model=list[UserResponse])
async def get_users( 
    offset: int = Query(default=0, ge=0),
    limit: int = Query(default=20, ge=1, le=100),
    session: AsyncSession = Depends(get_db)):
    return await user_service.list_users(offset=offset, limit=limit, session=session)

@router.patch("/me", response_model=UserResponse)
async def patch_user(
    update_data: UserUpdate,
    session: AsyncSession = Depends(get_db)
):
    pass

@router.get("/me", response_model=UserResponse)
async def get_me(
    user: User,
    session: AsyncSession = Depends(get_db)
):
    pass

@router.delete("/me")
async def delete_me(
    user: User,
    session: AsyncSession = Depends(get_db)
):
    pass
