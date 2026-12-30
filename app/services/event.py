from uuid import UUID

from app.repository.event import EventRepository
from app.schema.event import EventCreate, EventUpdate
from app.models.event import Event
import logging

logger = logging.getLogger(__name__)


class EventService:
    def __init__(self, repository: EventRepository):
        self.repository = repository

    # 1. Create Event
    async def create_event(self, event_data: EventCreate) -> Event:
        logger.info("Create event requested | title=%s", event_data.title)
        try:
            event = await self.repository.create(event_data)
            logger.info("Event created | event_id=%s title=%s", event.id, event.title)
            return event
        except Exception as e:
            logger.error("Create event failed | title=%s error=%r", event_data.title, e)
            raise

    # 2. Get Event By ID
    async def get_event_by_id(self, event_id: UUID) -> Event:
        logger.info("Get event requested | event_id=%s", event_id)
        event = await self.repository.get_by_id(event_id)

        if event is None:
            logger.warning("Event not found | event_id=%s", event_id)
            raise ValueError("Event not found")

        logger.info("Event fetched | event_id=%s title=%s", event.id, event.title)
        return event

    # 3. Get All Events
    async def get_all_events(self) -> list[Event]:
        logger.info("Get all events requested")
        events = await self.repository.get_all()
        logger.info("Events fetched | count=%d", len(events))
        return events

    # 4. Update Event
    async def update_event(self, event_id: UUID, event_update: EventUpdate) -> Event:
        logger.info("Update event requested | event_id=%s", event_id)

        event = await self.repository.get_by_id(event_id)
        if event is None:
            logger.warning("Update failed: event not found | event_id=%s", event_id)
            raise ValueError("Event not found")

        update_data = event_update.model_dump(exclude_unset=True)
        logger.info("Update data | event_id=%s data=%s", event_id, update_data)

        new_start_at = update_data.get("start_at", event.start_at)
        new_end_at = update_data.get("end_at", event.end_at)
        if new_end_at <= new_start_at:
            logger.warning("Update failed: invalid date range | event_id=%s", event_id)
            raise ValueError("End date must be after start date")

        updated = await self.repository.update(event_id, event_update)
        logger.info("Update success | event_id=%s title=%s", event_id, updated.title)
        return updated

    # 5. Delete Event
    async def delete_event(self, event_id: UUID) -> None:
        logger.info("Delete event requested | event_id=%s", event_id)
        event = await self.repository.get_by_id(event_id)

        if event is None:
            logger.warning("Delete failed: event not found | event_id=%s", event_id)
            raise ValueError("Event not found")

        await self.repository.delete(event)
        logger.info("Event deleted | event_id=%s title=%s", event_id, event.title)