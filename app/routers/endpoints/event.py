from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException, status, Request
from sqlalchemy.ext.asyncio import AsyncSession

from app.db.database import get_db
from app.models.user import User
from app.repository.event import EventRepository
from app.routers.dependencies import require_admin_service
from app.services.event import EventService
from app.schema.event import (
    EventCreate,
    EventUpdate,
    EventResponse,
)

router = APIRouter(prefix="/events", tags=["Events"])


def get_event_service(db: AsyncSession = Depends(get_db)) -> EventService:
    return EventService(EventRepository(db))


# 1. Create Event
@router.post(
    "/",
    response_model=EventResponse,
    status_code=status.HTTP_201_CREATED,
)
async def create_event(
    event_data: EventCreate,
    service: EventService = Depends(get_event_service),
    admin: User = Depends(require_admin_service),
):
    return await service.create_event(event_data)


# 2. Get Event By ID
@router.get(
    "/{event_id}",
    response_model=EventResponse,
)
async def get_event(
    event_id: UUID,
    service: EventService = Depends(get_event_service),
):
    try:
        return await service.get_event_by_id(event_id)
    except ValueError:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Event not found",
        )


# 3. Get All Events
@router.get(
    "/",
    response_model=list[EventResponse],
)
async def get_events(
    service: EventService = Depends(get_event_service),
):
    return await service.get_all_events()


# 4. Update Event
@router.patch(
    "/{event_id}",
)
async def update_event(
    event_id: UUID,
    event_data: EventUpdate,
    service: EventService = Depends(get_event_service),
    admin: User = Depends(require_admin_service),
):
    try:
        return await service.update_event(event_id, event_data)
    except ValueError as exc:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND
            if str(exc) == "Event not found"
            else status.HTTP_422_UNPROCESSABLE_ENTITY,
            detail=str(exc),
        )


# 5. Delete Event
@router.delete(
    "/{event_id}",
    status_code=status.HTTP_204_NO_CONTENT,
)
async def delete_event(
    event_id: UUID,
    service: EventService = Depends(get_event_service),
    admin: User = Depends(require_admin_service),
):
    try:
        await service.delete_event(event_id)
    except ValueError:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Event not found",
        )
