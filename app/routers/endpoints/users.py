from fastapi import APIRouter, Depends
from starlette import status
from sqlalchemy.ext.asyncio import AsyncSession
from app.db.database import get_db
from app.models.user import Role
from app.schema.user import UserResponse, UserCreate
from app.services.user import create_user_service, get_user_by_id_service, get_users

router = APIRouter(prefix='/users', tags=['users',])



@router.get("/", status_code=status.HTTP_200_OK, response_model=list[UserResponse])
async def list_users(db: AsyncSession = Depends(get_db)):
    return await get_users(db)

@router.get("/{user_id}", status_code=status.HTTP_200_OK)
async def get_user(user_id:str, db: AsyncSession = Depends(get_db)):
    return await get_user_by_id_service(db, user_id)

@router.post("/", status_code=status.HTTP_201_CREATED, response_model=UserResponse)
async def create_user(db: AsyncSession, user_create: UserCreate):
    return await create_user_service(db, name=user_create.name, email=user_create.email, hashed_password=user_create.password, role=user_create.roles)