from uuid import UUID

from app.repository.event import EventRepository
from app.schema.event import EventCreate, EventUpdate
from app.models.event import Event


class EventService:
    def __init__(self, repository: EventRepository):
        self.repository = repository

    # 1. Create Event
    async def create_event(self, event_data: EventCreate) -> Event:
        return await self.repository.create(event_data)

    # 2. Get Event By ID
    async def get_event_by_id(self, event_id: UUID) -> Event:
        event = await self.repository.get_by_id(event_id)

        if event is None:
            raise ValueError("Event not found")

        return event

    # 3. Get All Events
    async def get_all_events(self) -> list[Event]:
        return await self.repository.get_all()

    # 4. Update Event
    async def update_event(self, event_id: UUID, event_update: EventUpdate) -> Event:

        event = await self.repository.get_by_id(event_id)

        if event is None:
            raise ValueError("Event not found")

        update_data = event_update.model_dump(exclude_unset=True)

        new_start_at = update_data.get("start_at", event.start_at)
        new_end_at = update_data.get("end_at", event.end_at)

        if new_end_at <= new_start_at:
            raise ValueError("End date must be after start date")

        return await self.repository.update(event_id, event_update)

    # 5. Delete Event
    async def delete_event(self, event_id: UUID) -> None:
        event = await self.repository.get_by_id(event_id)

        if event is None:
            raise ValueError("Event not found")

        await self.repository.delete(event)
