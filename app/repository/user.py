from uuid import UUID

from sqlalchemy import delete, select
from sqlalchemy.ext.asyncio import AsyncSession
from pydantic import EmailStr
from app.auth.utils import hash_password
from app.models.user import Role, User
from app.schema.user import UserUpdate


async def get_users_db(db: AsyncSession) -> list[User]:
    query = select(User)
    result = await db.execute(query)
    return list(result.scalars().all())


async def get_user_by_id_db(db: AsyncSession, user_id: str):
    query = select(User).where(User.id == user_id)
    result = await db.execute(query)
    return result.scalar_one_or_none()


async def verify_email(db: AsyncSession, email: str):
    query = select(User).where(User.email == email)
    result = await db.execute(query)
    return result.scalar_one_or_none()


async def create_user_db(
    username: str, email: str, hashed_password: str, role: str | Role, db: AsyncSession
) -> User:

    if isinstance(role, str):
        role = Role(role)  # "admin" → Role.ADMIN

    new_user = User(
        username=username,
        email=email,
        hashed_password=hash_password(hashed_password),
        role=role,
    )
    print(new_user.hashed_password)
    db.add(new_user)
    await db.commit()
    await db.refresh(new_user)
    return new_user


async def update_user_db(data: UserUpdate, user_id: User, db: AsyncSession):

    get_user = await get_user_by_id_db(db, user_id)

    update_data = data.model_dump(exclude_unset=True)

    if "hashed_password" in update_data:
        new_password = update_data.pop("hashed_password")
        if new_password:
            update_data["hashed_password"] = hash_password(new_password)
            print(f"this is new password: {new_password}")

    for field, value in update_data.items():
        setattr(get_user, field, value)

    await db.commit()
    await db.refresh(get_user)
    return get_user


async def delete_user_id_db(user_id: UUID, db: AsyncSession) -> bool:
    result = await db.execute(delete(User).where(User.id == user_id))
    await db.commit()
    return result.rowcount > 0


async def get_user_by_email_db(email: EmailStr, db: AsyncSession):

    query = select(User).where(User.email == email)
    result = await db.execute(query)
    return result.scalar_one_or_none()


async def get_users_active_db(db: AsyncSession):

    query = select(User).where(User.is_active == True)
    result = await db.execute(query)
    return list(result.scalars().all())


async def check_email_exists_db(email: str, db: AsyncSession) -> bool:
    query = select(User).where(User.email == email)
    result = await db.execute(query)
    return result.scalar_one_or_none() is not None
