
from sqlalchemy import select

from app.models.user import Role, User
from sqlalchemy.ext.asyncio import AsyncSession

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

async def create_user_db(name: str, email: str, hashed_password: str, role: str | Role, db: AsyncSession) -> User:

    if isinstance(role, str):
        role = Role(role)   # "admin" → Role.ADMIN

    new_user = User(
        name=name,
        email=email,
        hashed_password=hashed_password,
        role=role
    )

    db.add(new_user)
    await db.commit()
    await db.refresh(new_user)
    return new_user