from uuid import UUID

from fastapi import Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from starlette import status

from app.db.database import get_db
from app.models.user import User, Role
from app.repository.user import get_user_by_id_db
from app.services.token import get_current_user
from app.services.user import get_user_by_email_service


async def get_current_admin(
    email: User = Depends(get_current_user), db: AsyncSession = Depends(get_db)
) -> User:

    user = await get_user_by_email_service(db, email)

    if not user:
        raise HTTPException(status_code=401, detail="User not found")

    if user.role != Role.ADMIN:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Admin access required",
        )

    return user


async def require_admin_service(user_id: UUID, db: AsyncSession):
    user = await get_user_by_id_db(db, user_id)

    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found",
        )

    if not user.is_active:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Inactive User",
        )

    if user.role != Role.ADMIN:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Admin access required",
        )

    return user
