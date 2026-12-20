from uuid import UUID

from fastapi import Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from starlette import status

from app.db.database import get_db
from app.models.user import User, Role
from app.repository.user import get_user_by_id_db
from app.services.token import get_current_user
from app.services.user import get_user_by_email_service
import logging

logger = logging.getLogger(__name__)


async def require_admin_service(user_id: UUID, db: AsyncSession = Depends(get_db)):
    logger.info("Admin check requested | user_id=%s", user_id)

    user = await get_user_by_id_db(db, user_id)

    if not user:
        logger.warning("Admin check failed: user not found | user_id=%s", user_id)
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found",
        )

    if not user.is_active:
        logger.warning(
            "Admin check failed: inactive user | user_id=%s email=%s",
            user.id,
            user.email,
        )
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Inactive User",
        )

    if user.role != Role.ADMIN:
        print("this is not a admin!")
        logger.warning(
            "Admin check failed: not admin | user_id=%s email=%s role=%s",
            user.id,
            user.email,
            user.role,
        )
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Admin access required",
        )

    logger.info("Admin check passed | user_id=%s email=%s", user.id, user.email)
    return user
