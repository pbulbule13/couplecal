from pydantic import BaseModel
from typing import Optional, List
from datetime import datetime


class VoiceCommandRequest(BaseModel):
    command: str
    user_id: Optional[str] = None
    context: Optional[dict] = None


class EventExtractionResponse(BaseModel):
    title: Optional[str] = None
    description: Optional[str] = None
    location: Optional[str] = None
    start_time: Optional[str] = None
    end_time: Optional[str] = None
    event_type: Optional[str] = "other"
    attendees: Optional[List[str]] = []
    error: Optional[str] = None
    confidence: Optional[float] = None


class EventCreationRequest(BaseModel):
    command: str
    token: str  # JWT token for calendar service


class EventCreationResponse(BaseModel):
    success: bool
    event: Optional[dict] = None
    message: str
    suggestions: Optional[str] = None


class AgentStatusResponse(BaseModel):
    service: str
    version: str
    llm_status: dict
    calendar_service_url: str
