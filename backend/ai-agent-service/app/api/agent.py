from fastapi import APIRouter, HTTPException, status
import httpx
import logging

from app.schemas.agent import (
    VoiceCommandRequest,
    EventExtractionResponse,
    EventCreationRequest,
    EventCreationResponse,
    AgentStatusResponse,
)
from app.agents.calendar_agent import calendar_agent
from app.core.llm_client import llm_client
from app.core.config import settings

logger = logging.getLogger(__name__)

router = APIRouter(prefix="/api/agent", tags=["agent"])


@router.post("/extract-event", response_model=EventExtractionResponse)
async def extract_event(request: VoiceCommandRequest):
    """Extract event details from natural language command."""

    event_data = await calendar_agent.process_command(request.command)

    return EventExtractionResponse(**event_data)


@router.post("/create-event", response_model=EventCreationResponse)
async def create_event_from_command(request: EventCreationRequest):
    """Extract event from command and create it in calendar service."""

    # Step 1: Extract event details from command
    event_data = await calendar_agent.process_command(request.command)

    if "error" in event_data:
        return EventCreationResponse(
            success=False, message=f"Failed to parse command: {event_data['error']}"
        )

    # Step 2: Get suggestions for improvement
    suggestions = await calendar_agent.suggest_improvements(event_data)

    # Step 3: Create event in calendar service
    try:
        async with httpx.AsyncClient() as client:
            # Prepare event data for calendar service
            calendar_event = {
                "title": event_data["title"],
                "description": event_data.get("description"),
                "location": event_data.get("location"),
                "start_time": event_data["start_time"],
                "end_time": event_data["end_time"],
                "event_type": event_data.get("event_type", "other"),
                "attendee_ids": [],
            }

            response = await client.post(
                f"{settings.CALENDAR_SERVICE_URL}/api/events",
                json=calendar_event,
                headers={"Authorization": f"Bearer {request.token}"},
                timeout=10.0,
            )

            if response.status_code == 201:
                created_event = response.json()
                return EventCreationResponse(
                    success=True,
                    event=created_event,
                    message="Event created successfully!",
                    suggestions=suggestions,
                )
            else:
                return EventCreationResponse(
                    success=False,
                    message=f"Failed to create event: {response.text}",
                    suggestions=suggestions,
                )

    except httpx.RequestError as e:
        logger.error(f"Error connecting to calendar service: {e}")
        return EventCreationResponse(
            success=False,
            message=f"Could not connect to calendar service: {str(e)}",
            suggestions=suggestions,
        )


@router.get("/status", response_model=AgentStatusResponse)
async def get_agent_status():
    """Get AI agent service status."""

    return AgentStatusResponse(
        service="AI Agent Service",
        version=settings.VERSION,
        llm_status=llm_client.get_status(),
        calendar_service_url=settings.CALENDAR_SERVICE_URL,
    )


@router.post("/chat")
async def chat_with_agent(request: VoiceCommandRequest):
    """General chat endpoint for conversational AI."""

    system_prompt = """You are a helpful calendar assistant for CoupleCal, a family scheduling app.

You help users:
- Create calendar events from natural language
- Answer questions about their schedule
- Provide suggestions for better time management
- Handle family coordination

Be friendly, concise, and helpful."""

    response = await llm_client.generate(system_prompt, request.command)

    if not response:
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail="AI service temporarily unavailable",
        )

    return {"response": response, "command": request.command}
