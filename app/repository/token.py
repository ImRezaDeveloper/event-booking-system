from datetime import datetime
from uuid import UUID

from sqlalchemy import select, update
from sqlalchemy.ext.asyncio import AsyncSession
import hashlib

from app.auth.jwt_handler import create_refresh_token
from app.models.token import RefreshToken
from app.schema.token import RefreshRequest


async def get_token_db(token: str, db: AsyncSession):
    # turn token into a hash
    token_hash = hashlib.sha256(token.encode()).hexdigest()

    query = select(RefreshToken).where(RefreshToken.token_hash == token_hash)
    result = await db.execute(query)
    return result.scalar_one_or_none()


async def create_refresh_token_db(
    token_hash: str,
    user_id: UUID,
    family_id: str,
    expires_at: datetime,
    db: AsyncSession,
) -> RefreshToken:

    new_token = RefreshToken(
        token_hash=token_hash,
        user_id=user_id,
        family_id=family_id,
        expires_at=expires_at,
    )
    db.add(new_token)
    await db.commit()
    await db.refresh(new_token)
    return new_token


async def revoke_family_db(family_id: str, db: AsyncSession):
    query = (
        update(RefreshToken)
        .where(RefreshToken.family_id == family_id)
        .where(RefreshToken.revoked_at.is_(None))
        .values(revoked_at=datetime.utcnow())
    )
    await db.execute(query)
    await db.commit()
