from sqlalchemy import Column, String, DateTime, ForeignKey, Enum
from sqlalchemy.orm import relationship
from datetime import datetime
import uuid
import enum

from app.db.database import Base
from app.models.types import UUID


class UserRole(str, enum.Enum):
    HUSBAND = "husband"
    WIFE = "wife"
    CHILD = "child"
    CAREGIVER = "caregiver"


class User(Base):
    __tablename__ = "users"

    id = Column(UUID(), primary_key=True, default=uuid.uuid4)
    family_id = Column(UUID(), ForeignKey("families.id"), nullable=False)
    email = Column(String(255), unique=True, nullable=False, index=True)
    hashed_password = Column(String(255), nullable=False)
    first_name = Column(String(100), nullable=False)
    last_name = Column(String(100), nullable=False)
    role = Column(Enum(UserRole), nullable=False)
    created_at = Column(DateTime(timezone=True), default=datetime.utcnow)
    updated_at = Column(DateTime(timezone=True), default=datetime.utcnow, onupdate=datetime.utcnow)

    # Relationships
    family = relationship("Family", back_populates="users")
    created_events = relationship("Event", back_populates="creator", foreign_keys="Event.created_by")
    attending_events = relationship("EventAttendee", back_populates="user")
