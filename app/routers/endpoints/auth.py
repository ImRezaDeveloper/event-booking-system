from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException
from fastapi.security import OAuth2PasswordRequestForm
from starlette import status

from app.core.config import settings
from app.db.database import get_db
from app.models.user import User
from app.schema.token import Token, RefreshRequest
from app.schema.user import UserResponse
from app.services.token import generate_token, get_current_user, logout_service
from sqlalchemy.ext.asyncio import AsyncSession

from app.services.user import get_user_by_email_service

router = APIRouter(prefix=f"{settings.API_V1_STR}/auth", tags=["auth"])


@router.post("/login", response_model=Token)
async def login_for_access_token(
    form_data: OAuth2PasswordRequestForm = Depends(),
    db: AsyncSession = Depends(get_db),
):
    return await generate_token(db, form_data)


@router.get("/users", status_code=200, response_model=UserResponse)
async def read_current_user(
    email: User = Depends(get_current_user), user: AsyncSession = Depends(get_db)
):
    return await get_user_by_email_service(user, email)


@router.post("/logout", status_code=status.HTTP_200_OK)
async def logout(token: RefreshRequest, db: AsyncSession = Depends(get_db)):
    return await logout_service(token, db)
