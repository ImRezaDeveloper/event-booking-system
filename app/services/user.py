from typing import Annotated
from uuid import UUID

from fastapi.exceptions import HTTPException
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.user import Role
from app.repository.user import (
    create_user_db,
    delete_user_id_db,
    get_users_active_db,
    get_user_by_email_db,
    get_user_by_id_db,
    get_users_db,
    update_user_db,
    get_admin_client_db
)
from app.schema.user import UserUpdate


async def get_users(db: AsyncSession):
    users = await get_users_db(db)

    if not users:
        return "there is no any users"

    return users


async def get_user_by_id_service(db: AsyncSession, user_id: str):

    user = await get_user_by_id_db(db, user_id)

    if not user:
        return {"user not found!"}

    return user


async def get_user_by_email_service(db: AsyncSession, email: str):

    user = await get_user_by_email_db(email, db)

    if not user:
        return HTTPException(status_code=404, detail="email not found")

    return user


async def create_user_service(
    db: AsyncSession,
    username: str,
    email: str,
    hashed_password: str,
    role: Annotated[str, Role == None] = None,
):
    new_user = await create_user_db(
        username=username,
        email=email,
        hashed_password=hashed_password,
        role=role,
        db=db,
    )

    return new_user


async def update_user_service(db: AsyncSession, user_data: UserUpdate, user_id: str):

    user = await get_user_by_id_db(db, user_id)

    if not user:
        raise HTTPException(status_code=404, detail="user not found!")

    updated_user = await update_user_db(user_data, user_id, db)

    return updated_user


async def delete_user_service(user_id: UUID, db: AsyncSession) -> None:
    user = await get_user_by_id_db(db, user_id)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    await delete_user_id_db(user_id, db)


async def get_users_active_service(db: AsyncSession):

    users = await get_users_active_db(db)

    if not users:
        return HTTPException(status_code=404, detail="there is no users")

    return users

async def get_admin_client_service(user_id: UUID, db: AsyncSession):
    
    user = await get_admin_client_db(user_id, db)
    
    if user.role != "admin":
        return "you are not admin"
    
    return user