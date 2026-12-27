import hashlib
from datetime import datetime, timedelta
from uuid import UUID, uuid4
import logging
from fastapi import Depends, HTTPException
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from jose import JWTError, jwt
from pydantic import ValidationError
from sqlalchemy import select
from starlette import status
from app.auth.jwt_handler import (
    create_access_token,
    create_refresh_token,
    decode_token_test,
)
from app.core.config import settings
from dotenv import load_dotenv
import os
from app.db.database import get_db
from app.models.token import RefreshToken
from app.models.user import User
from app.repository.token import get_token_db, create_refresh_token_db, revoke_family_db
from app.schema.token import TokenPayload, RefreshRequest
from app.services.user import get_user_by_email_service, get_user_by_id_service
from sqlalchemy.ext.asyncio import AsyncSession
from app.auth.utils import verify_password

load_dotenv()

oauth2_scheme = OAuth2PasswordBearer(tokenUrl=f"{settings.API_V1_STR}/auth/login")
logger = logging.getLogger(__name__)

REFRESH_KEY = os.getenv("REFRESH_SECRET_KEY")
ALGORITHM = os.getenv("ALGORITHM")


async def generate_token(db: AsyncSession, form_data: OAuth2PasswordRequestForm):
    user = await get_user_by_email_service(db, form_data.username)

    if not user:
        logger.warning("Login failed, user not found | email=%s", form_data.username)
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect email or password",
            headers={"WWW-Authenticate": "Bearer"},
        )

    if not verify_password(form_data.password, user.hashed_password):
        logger.warning("Login failed: wrong password | email=%s", form_data.username)
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect email or password",
            headers={"WWW-Authenticate": "Bearer"},
        )

    access_token_expires = timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)
    access_token = create_access_token(
        subject=user.email,
        roles=user.role,
        expires_delta=access_token_expires,
    )
    refresh_token = create_refresh_token(subject=user.email)
    token_hash = hashlib.sha256(refresh_token.encode()).hexdigest()
    family_id = str(uuid4())
    expires_at = datetime.utcnow() + timedelta(days=settings.REFRESH_TOKEN_EXPIRE_DAYS)

    refresh_token_db = await create_refresh_token_db(
        token_hash=token_hash,
        user_id=user.id,
        family_id=family_id,
        expires_at=expires_at,
        db=db,
    )

    return {
        "access_token": access_token,
        "refresh_token": refresh_token,
        "refresh_token_db": refresh_token_db,
        "token_type": "bearer",
    }


async def get_current_user(
    token: str = Depends(oauth2_scheme),
    db: AsyncSession = Depends(get_db),
) -> User:
    try:
        # payload = decode_token(token)
        # only for testing
        payload = decode_token_test(token)
        token_data = TokenPayload(**payload)
        if (
            token_data.exp is None
            or datetime.fromtimestamp(token_data.exp) < datetime.now()
        ):
            raise HTTPException(401, "Token expired")
    except (JWTError, ValidationError):
        raise HTTPException(403, "Could not validate credentials")

    user = await get_user_by_email_service(db, token_data.sub)
    if not user:
        raise HTTPException(401, "User not found")
    if not user.is_active:
        raise HTTPException(400, "Inactive user")
    return user


async def refresh_token_service(data: RefreshRequest, db: AsyncSession):
    try:
        payload = jwt.decode(data.refresh_token, REFRESH_KEY, algorithms=[ALGORITHM])
        email = payload.get("sub")
    except JWTError as e:
        print("JWT ERROR:", repr(e))
        raise HTTPException(status_code=403, detail="Invalid refresh token")

    # important
    token_in_db = await get_token_db(data.refresh_token, db)

    if not token_in_db:
        raise HTTPException(status_code=403, detail="Refresh token not found")

    # check exist user
    result = await db.execute(select(User).where(User.email == email))
    user = result.scalar_one_or_none()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    if token_in_db.consumed_at is not None:
        await revoke_family_db(token_in_db.family_id, db)
        raise HTTPException(403, "Refresh token reuse detected")

    if token_in_db.revoked_at is not None:
        raise HTTPException(403, "Refresh token revoked")

    if token_in_db.expires_at < datetime.utcnow():
        raise HTTPException(403, "Refresh token expired")

    # set consumed for old token or previous token
    token_in_db.consumed_at = datetime.utcnow()

    new_refresh_token = create_refresh_token(subject=user.email)
    new_token_hash = hashlib.sha256(new_refresh_token.encode()).hexdigest()
    expires_at = datetime.utcnow() + timedelta(days=settings.REFRESH_TOKEN_EXPIRE_DAYS)

    await create_refresh_token_db(
        token_hash=new_token_hash,
        family_id=token_in_db.family_id,
        expires_at=expires_at,
        user_id=user.id,
        db=db,
    )

    new_access_token = create_access_token(subject=user.email, roles=user.role)

    return {
        "access_token": new_access_token,
        "refresh_token": new_refresh_token,
        "token_type": "bearer",
    }


async def logout_service(token: RefreshRequest, db: AsyncSession):
    logger.info("Logout attempt started")

    try:
        payload = jwt.decode(token.refresh_token, REFRESH_KEY, algorithms=[ALGORITHM])
        email = payload.get("sub")
    except JWTError as e:
        logger.warning("Logout failed: invalid refresh token | error=%s", repr(e))
        raise HTTPException(status_code=403, detail="Invalid refresh token")

    token_in_db = await get_token_db(token.refresh_token, db)

    if not token_in_db:
        logger.warning("Logout failed: refresh token not found | email=%s", email)
        raise HTTPException(status_code=403, detail="Refresh token not found")

    # check exist user
    result = await db.execute(select(User).where(User.email == email))
    user = result.scalar_one_or_none()
    if not user:
        logger.warning("Logout failed: user not found | email=%s", email)
        raise HTTPException(status_code=404, detail="User not found")

    logger.info(
        "Logout success: revoking token family | user_id=%s email=%s family_id=%s",
        user.id,
        user.email,
        token_in_db.family_id,
    )

    await revoke_family_db(token_in_db.family_id, db)

    return {"detail": "Token revoked successfully"}
