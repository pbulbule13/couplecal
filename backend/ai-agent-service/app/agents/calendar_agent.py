"""Calendar Agent - Converts natural language to calendar events."""

import json
import logging
from typing import Optional, Dict, Any
from datetime import datetime
from dateutil import parser as date_parser

from app.core.llm_client import llm_client

logger = logging.getLogger(__name__)


class CalendarAgent:
    """Agent for converting natural language commands to calendar events."""

    SYSTEM_PROMPT = """You are a calendar assistant that converts natural language commands into structured calendar events.

Your task is to extract calendar event information from user commands and return a JSON object with the following structure:

{
    "title": "Event title",
    "description": "Event description (optional)",
    "location": "Event location (optional)",
    "start_time": "ISO 8601 datetime",
    "end_time": "ISO 8601 datetime",
    "event_type": "work|class|pickup|dropoff|appointment|personal|family|other",
    "attendees": ["list of attendee names if mentioned"]
}

Rules:
1. Always infer reasonable defaults (e.g., 1 hour duration if not specified)
2. Use current date/time context for relative dates (e.g., "tomorrow", "next week")
3. Set event_type based on context clues
4. Return ONLY valid JSON, no additional text
5. If you cannot extract enough information, return an error JSON: {"error": "Insufficient information"}

Current date and time: {current_datetime}

Examples:
Input: "Schedule a dentist appointment tomorrow at 2 PM"
Output: {{"title": "Dentist Appointment", "start_time": "2025-11-11T14:00:00", "end_time": "2025-11-11T15:00:00", "event_type": "appointment"}}

Input: "Family dinner on Friday at 6:30 PM at Mario's Restaurant"
Output: {{"title": "Family Dinner", "location": "Mario's Restaurant", "start_time": "2025-11-15T18:30:00", "end_time": "2025-11-15T20:00:00", "event_type": "family"}}
"""

    async def process_command(self, command: str) -> Dict[str, Any]:
        """Process natural language command and extract event details."""

        try:
            # Get current datetime for context
            current_datetime = datetime.now().isoformat()
            system_prompt = self.SYSTEM_PROMPT.format(current_datetime=current_datetime)

            # Generate response from LLM
            response = await llm_client.generate(system_prompt, command)

            if not response:
                return {"error": "Failed to process command - all LLMs unavailable"}

            # Parse JSON response
            try:
                event_data = json.loads(response)

                # Validate required fields
                if "error" in event_data:
                    return event_data

                if not event_data.get("title"):
                    return {"error": "Could not extract event title from command"}

                # Ensure datetime fields are present
                if not event_data.get("start_time"):
                    return {"error": "Could not extract event start time from command"}

                # Add default end time if not present (1 hour after start)
                if not event_data.get("end_time"):
                    start_dt = date_parser.parse(event_data["start_time"])
                    end_dt = start_dt.replace(hour=start_dt.hour + 1)
                    event_data["end_time"] = end_dt.isoformat()

                # Set default event type if not present
                if not event_data.get("event_type"):
                    event_data["event_type"] = "other"

                logger.info(f"Successfully processed command: {command}")
                return event_data

            except json.JSONDecodeError as e:
                logger.error(f"Failed to parse LLM response as JSON: {e}")
                return {"error": "Failed to parse event data from command"}

        except Exception as e:
            logger.error(f"Error processing command: {e}")
            return {"error": f"Internal error: {str(e)}"}

    async def suggest_improvements(self, event_data: Dict[str, Any]) -> Optional[str]:
        """Suggest improvements or clarifications for an event."""

        system_prompt = """You are a helpful calendar assistant. Review the following event and suggest any improvements, missing details, or potential conflicts.

Keep suggestions brief and actionable. If the event looks complete, respond with "Event looks good!"

Event details to review:
"""

        event_json = json.dumps(event_data, indent=2)
        response = await llm_client.generate(system_prompt, event_json)
        return response


# Global calendar agent instance
calendar_agent = CalendarAgent()
