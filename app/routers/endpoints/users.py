from uuid import UUID

from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from starlette import status

from app.db.database import get_db
from app.models.user import User
from app.schema.user import UserCreate, UserResponse, UserUpdate
from app.services.token import get_current_user
from app.services.user import (
    create_user_service,
    delete_user_service,
    get_user_by_id_service,
    get_users,
    get_users_active_service,
    update_user_service,
)
from app.routers.dependencies import require_admin_service

router = APIRouter(
    prefix="/users",
    tags=[
        "users",
    ],
)


# @router.get('/', status_code=200)
# async def get_active_users(db: AsyncSession = Depends(get_db)):
#     return await get_users_active_service(db)


@router.get("/admin", status_code=status.HTTP_200_OK, response_model=UserResponse)
async def get_admin_client(admin: User = Depends(require_admin_service)):
    return admin


# @router.get("/", status_code=status.HTTP_200_OK, response_model=list[UserResponse])
# async def list_users(db: AsyncSession = Depends(get_db)):
#     return await get_users(db)


# @router.get("/{user_id}", status_code=status.HTTP_200_OK, response_model=UserResponse)
# async def get_user(
#     user_id: str,
#     db: AsyncSession = Depends(get_db),
#     get_current_usr: User = Depends(get_current_user),
# ):
#     return await get_user_by_id_service(db, user_id, get_current_usr)


@router.post("/", status_code=status.HTTP_201_CREATED)
async def create_user(user_create: UserCreate, db: AsyncSession = Depends(get_db)):
    return await create_user_service(
        db,
        username=user_create.username,
        email=user_create.email,
        hashed_password=user_create.hashed_password,
        role=user_create.roles[0],
    )


@router.patch("/{user_id}", status_code=status.HTTP_201_CREATED)
async def update_user(
    user_update: UserUpdate,
    user_id: str,
    db: AsyncSession = Depends(get_db),
    admin: User = Depends(require_admin_service),
):
    return await update_user_service(db, user_update, user_id)


@router.delete("/{user_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_user(
    user_id: UUID,
    db: AsyncSession = Depends(get_db),
    get_user: User = Depends(get_current_user),
    admin: User = Depends(require_admin_service),
):
    await delete_user_service(user_id, db)
