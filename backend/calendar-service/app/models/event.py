from sqlalchemy import Column, String, DateTime, ForeignKey, Enum, Text, JSON
from sqlalchemy.orm import relationship
from datetime import datetime
import uuid as uuid_lib
import enum

from app.db.database import Base
from app.models.types import UUID


class EventType(str, enum.Enum):
    WORK = "work"
    CLASS = "class"
    PICKUP = "pickup"
    DROPOFF = "dropoff"
    APPOINTMENT = "appointment"
    PERSONAL = "personal"
    FAMILY = "family"
    OTHER = "other"


class EventSource(str, enum.Enum):
    MANUAL = "manual"
    VOICE = "voice"
    IMAGE_EXTRACTION = "image_extraction"
    GOOGLE_CALENDAR = "google_calendar"
    RECURRING = "recurring"


class Event(Base):
    __tablename__ = "events"

    id = Column(UUID(), primary_key=True, default=uuid_lib.uuid4)
    family_id = Column(UUID(), ForeignKey("families.id"), nullable=False)
    created_by = Column(UUID(), ForeignKey("users.id"), nullable=False)
    title = Column(String(500), nullable=False)
    description = Column(Text)
    location = Column(String(500))
    start_time = Column(DateTime(timezone=True), nullable=False)
    end_time = Column(DateTime(timezone=True), nullable=False)
    event_type = Column(Enum(EventType), nullable=False, default=EventType.OTHER)
    source = Column(Enum(EventSource), nullable=False, default=EventSource.MANUAL)
    event_metadata = Column(JSON, default=dict)
    created_at = Column(DateTime(timezone=True), default=datetime.utcnow)
    updated_at = Column(DateTime(timezone=True), default=datetime.utcnow, onupdate=datetime.utcnow)

    # Relationships
    family = relationship("Family", back_populates="events")
    creator = relationship("User", back_populates="created_events", foreign_keys=[created_by])
    attendees = relationship("EventAttendee", back_populates="event")


class AttendeeRole(str, enum.Enum):
    ORGANIZER = "organizer"
    RESPONSIBLE = "responsible"
    PARTICIPANT = "participant"


class EventAttendee(Base):
    __tablename__ = "event_attendees"

    id = Column(UUID(), primary_key=True, default=uuid_lib.uuid4)
    event_id = Column(UUID(), ForeignKey("events.id"), nullable=False)
    user_id = Column(UUID(), ForeignKey("users.id"), nullable=False)
    role = Column(Enum(AttendeeRole), nullable=False, default=AttendeeRole.PARTICIPANT)
    created_at = Column(DateTime(timezone=True), default=datetime.utcnow)

    # Relationships
    event = relationship("Event", back_populates="attendees")
    user = relationship("User", back_populates="attending_events")
