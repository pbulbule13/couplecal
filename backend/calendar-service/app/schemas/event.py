from pydantic import BaseModel, Field, validator
from datetime import datetime
from typing import Optional, List
from uuid import UUID

from app.models.event import EventType, EventSource, AttendeeRole


class EventBase(BaseModel):
    title: str = Field(..., min_length=1, max_length=500)
    description: Optional[str] = None
    location: Optional[str] = None
    start_time: datetime
    end_time: datetime
    event_type: EventType = EventType.OTHER

    @validator("end_time")
    def end_after_start(cls, v, values):
        if "start_time" in values and v <= values["start_time"]:
            raise ValueError("end_time must be after start_time")
        return v


class EventCreate(EventBase):
    attendee_ids: Optional[List[UUID]] = []


class EventUpdate(BaseModel):
    title: Optional[str] = Field(None, min_length=1, max_length=500)
    description: Optional[str] = None
    location: Optional[str] = None
    start_time: Optional[datetime] = None
    end_time: Optional[datetime] = None
    event_type: Optional[EventType] = None


class EventAttendeeResponse(BaseModel):
    id: UUID
    user_id: UUID
    role: AttendeeRole

    class Config:
        from_attributes = True


class EventResponse(EventBase):
    id: UUID
    family_id: UUID
    created_by: UUID
    source: EventSource
    created_at: datetime
    updated_at: datetime
    attendees: List[EventAttendeeResponse] = []

    class Config:
        from_attributes = True
