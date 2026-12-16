from app.models.user import Role
from app.repository.user import create_user_db, get_user_by_id_db, get_users_db
from sqlalchemy.ext.asyncio import AsyncSession
from typing import Annotated
async def get_users(db: AsyncSession):
    users = await get_users_db(db)

    if not users:
        return {"there is no any user!"}
    
    return users

async def get_user_by_id_service(db: AsyncSession, user_id: str):

    user = await get_user_by_id_db(db, user_id)

    if not user:
        return {"user not found!"}

    return user

async def create_user_service(db: AsyncSession, name: str, email: str, hashed_password: str, role: Annotated[str, Role == None] = None):
    # TODO: Create new user in service section and connect it to router!
    new_user = await create_user_db(name=name, email=email, hashed_password=hashed_password, role=role, db=db)

    return new_user