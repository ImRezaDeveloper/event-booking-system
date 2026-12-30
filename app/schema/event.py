import enum
from datetime import datetime
from uuid import UUID

from pydantic import BaseModel, ConfigDict, Field, model_validator


class EventStatus(str, enum.Enum):
    DRAFT = "draft"  # particular for admin
    PUBLISHED = "published"
    CANCELLED = "cancelled"
    COMPLETED = "completed"


class EventBase(BaseModel):
    title: str = Field(min_length=3, max_length=255)
    price: int = Field(ge=0)
    capacity: int = Field(gt=0)
    place: str = Field(min_length=3)
    start_at: datetime
    end_at: datetime

    @model_validator(mode="after")
    def validate_event_dates(self):
        if self.end_at <= self.start_at:
            raise ValueError("end_at must be after start_at")
        return self


class EventCreate(EventBase):
    pass


class EventUpdate(BaseModel):
    title: str | None = Field(default=None, min_length=3, max_length=255)
    price: int | None = Field(default=None, ge=0)
    capacity: int | None = Field(default=None, gt=0)
    place: str | None = Field(default=None, min_length=3)
    start_at: datetime | None = None
    end_at: datetime | None = None
    status: EventStatus | None = None

    model_config = ConfigDict(
        json_schema_extra={
            "example": {
                "price": 250
            }
        }
    )


class EventResponse(EventBase):
    model_config = ConfigDict(from_attributes=True)

    id: UUID
    status: EventStatus


class EventDeleteResponse(BaseModel):
    message: str
    event_id: UUID
