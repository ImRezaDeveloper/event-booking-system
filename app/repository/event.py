from datetime import datetime
from typing import Annotated
from uuid import UUID

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.event import Event, EventStatus
from app.schema.event import EventCreate, EventUpdate


class EventRepository:
    def __init__(self, db: AsyncSession):
        self.db = db

    # 1. Create Event
    async def create(self, event_data: EventCreate) -> Event:
        event = Event(
            **event_data.model_dump(),
            status=EventStatus.DRAFT
        )

        self.db.add(event)
        await self.db.commit()
        await self.db.refresh(event)

        return event

    # 2. Get Specific Event
    async def get_by_id(self, event_id: UUID) -> Event | None:
        stmt = select(Event).where(Event.id == event_id)

        result = await self.db.execute(stmt)

        return result.scalar_one_or_none()

    # 3. Get All Events
    async def get_all(self) -> list[Event]:
        stmt = select(Event).order_by(Event.start_at.desc())

        result = await self.db.execute(stmt)

        return list(result.scalars().all())

    async def update(self, event_id: UUID, event_update: EventUpdate):
        event = await self.get_by_id(event_id)

        if event is None:
            return None

        update_data = event_update.model_dump(exclude_unset=True)

        new_start_at = update_data.get("start_at", event_update.start_at)
        new_end_at = update_data.get("end_at", event_update.end_at)

        if new_end_at <= new_start_at:
            raise ValueError("Invalid event date range")

        for field, value in update_data.items():
            setattr(event, field, value)

        await self.db.commit()
        await self.db.refresh(event)
        print("AFTER UPDATE:", event.title, event.price, event.capacity, event.start_at, event.end_at, event.status)
        return event

    # 4. Delete Event
    async def delete(self, event_id: UUID) -> None:
        event = await self.get_by_id(event_id)

        if not event:
            raise ValueError("there is no any event!")

        await self.db.delete(event)
        await self.db.commit()
