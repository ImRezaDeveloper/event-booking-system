from sqlalchemy.ext.asyncio import AsyncSession
from starlette import status

from app.db.database import get_db
from app.schema.token import RefreshRequest
from app.services.token import refresh_token_service
from fastapi import APIRouter, Depends

router = APIRouter(prefix="/tokens", tags=["tokens"])


@router.post("/refresh_token", status_code=status.HTTP_201_CREATED)
async def generate_refresh_token(
    data: RefreshRequest, db: AsyncSession = Depends(get_db)
):
    return await refresh_token_service(data, db)
