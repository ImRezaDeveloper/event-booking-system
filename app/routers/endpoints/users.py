from fastapi import APIRouter, Depends
from starlette import status
from sqlalchemy.ext.asyncio import AsyncSession
from app.db.database import get_db
from app.models.user import Role
from app.schema.user import UserResponse, UserCreate, UserUpdate
from app.services.user import create_user_service, get_user_by_id_service, get_users, update_user_service

router = APIRouter(prefix='/users', tags=['users',])



@router.get("/", status_code=status.HTTP_200_OK, response_model=list[UserResponse])
async def list_users(db: AsyncSession = Depends(get_db)):
    return await get_users(db)

@router.get("/{user_id}", status_code=status.HTTP_200_OK, response_model=UserResponse)
async def get_user(user_id:str, db: AsyncSession = Depends(get_db)):
    return await get_user_by_id_service(db, user_id)

@router.post("/", status_code=status.HTTP_201_CREATED)
async def create_user(user_create: UserCreate, db: AsyncSession = Depends(get_db)):
    return await create_user_service(db, username=user_create.username, email=user_create.email, hashed_password=user_create.password, role=user_create.roles[0])

@router.patch('/{user_id}', status_code=status.HTTP_201_CREATED)
async def update_user(user_update: UserUpdate, user_id: str, db: AsyncSession = Depends(get_db)):
    return await update_user_service(db, user_update, user_id)