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


async def require_admin_service(
    current_user: User = Depends(get_current_user),
) -> User:
    if not current_user.is_active:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Inactive User",
        )

    if current_user.role != Role.ADMIN:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Admin access required",
        )

    return current_user
