from app.auth.utils import hash_password, verify_password
from sqlalchemy import select

from app.models.user import Role, User
from sqlalchemy.ext.asyncio import AsyncSession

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

async def create_user_db(username: str, email: str, hashed_password: str, role: str | Role, db: AsyncSession) -> User:

    if isinstance(role, str):
        role = Role(role)   # "admin" → Role.ADMIN

    new_user = User(
        username=username,
        email=email,
        hashed_password=hash_password(hashed_password),
        role=role
    )
    print(new_user.hashed_password)
    db.add(new_user)
    await db.commit()
    await db.refresh(new_user)
    return new_user

async def update_user_db(data: UserUpdate, user: User, db:AsyncSession):
    
    # verfiy_passwords = verify_password(data.password, user.hashed_password)
    # if not verfiy_passwords:
    #     raise ValueError("your password is incorrect!")
    
    # verify_emails = await verify_email(db, data.email)
    # if not verify_emails:
    #     raise ValueError("Email already registered")
    
    update_data = data.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(user, field, value)
    await db.commit()
    await db.refresh(user)
    return user