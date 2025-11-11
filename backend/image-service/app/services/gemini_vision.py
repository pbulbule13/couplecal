"""Vision AI service for extracting calendar events from images with fallback support."""

import google.generativeai as genai
from openai import OpenAI
from PIL import Image
import io
import json
import logging
import base64
from typing import Dict, Any, Optional
from datetime import datetime

from app.core.config import settings

logger = logging.getLogger(__name__)

# Configure Gemini
genai.configure(api_key=settings.GOOGLE_API_KEY)

# Configure EURI (Euron AI)
euri_client = OpenAI(
    api_key=settings.EURON_API_KEY,
    base_url=settings.EURON_API_BASE
)

# Configure OpenAI
openai_client = OpenAI(api_key=settings.OPENAI_API_KEY)


class GeminiVisionService:
    """Service for processing images with Vision AI (Gemini → OpenAI fallback)."""

    def __init__(self):
        self.model = genai.GenerativeModel(settings.GOOGLE_MODEL)
        logger.info(f"✓ Vision AI initialized")
        logger.info(f"  Primary: Gemini {settings.GOOGLE_MODEL}")
        logger.info(f"  Fallback: OpenAI {settings.OPENAI_MODEL}")

    def _create_prompt(self) -> str:
        """Create the vision prompt for extracting calendar events."""
        current_datetime = datetime.now().isoformat()
        return f"""You are an AI assistant that extracts ALL calendar events from images.

Analyze this image carefully and extract EVERY calendar event, appointment, meeting, or scheduling information visible.

Current date and time: {current_datetime}

For EACH event found, extract:
1. Event title/name
2. Description (what the event is about)
3. Location (if mentioned)
4. Start date and time (in ISO format YYYY-MM-DDTHH:MM:SS)
5. End date and time (in ISO format YYYY-MM-DDTHH:MM:SS)
6. Event type (work, personal, appointment, family, social, or other)

If dates/times are not explicitly mentioned, make reasonable inferences based on context.
If it's a past date in the image but should be interpreted as future, adjust accordingly.
Look carefully at the ENTIRE image - there may be multiple events listed.

Return ONLY a valid JSON object with this structure:
{{
    "events": [
        {{
            "title": "string",
            "description": "string",
            "location": "string (or empty if not specified)",
            "start_time": "ISO datetime string",
            "end_time": "ISO datetime string",
            "event_type": "work/personal/appointment/family/social/other"
        }}
    ]
}}

IMPORTANT:
- Return ALL events you find in the "events" array
- If you see 5 events, return all 5
- If you see 10 events, return all 10
- Do NOT return just one event if there are multiple

If no event information can be extracted, return:
{{"events": [], "error": "No event information found in image"}}
"""

    def _extract_json_from_response(self, response_text: str) -> str:
        """Extract JSON from response, handling markdown code blocks."""
        if "```json" in response_text:
            logger.info("Found JSON in markdown code block (```json)")
            json_start = response_text.find("```json") + 7
            json_end = response_text.find("```", json_start)
            return response_text[json_start:json_end].strip()
        elif "```" in response_text:
            logger.info("Found content in markdown code block (```)")
            json_start = response_text.find("```") + 3
            json_end = response_text.find("```", json_start)
            return response_text[json_start:json_end].strip()
        return response_text

    async def _extract_with_euri(self, image_bytes: bytes) -> Optional[Dict[str, Any]]:
        """Extract event using EURI Vision (cost-effective fallback)."""
        logger.info("🔄 Attempting EURI Vision extraction...")
        logger.info(f"Using model: {settings.EURON_MODEL}")

        try:
            # Convert image to base64
            base64_image = base64.b64encode(image_bytes).decode('utf-8')

            response = euri_client.chat.completions.create(
                model=settings.EURON_MODEL,
                messages=[
                    {
                        "role": "user",
                        "content": [
                            {"type": "text", "text": self._create_prompt()},
                            {
                                "type": "image_url",
                                "image_url": {
                                    "url": f"data:image/jpeg;base64,{base64_image}"
                                }
                            }
                        ]
                    }
                ],
                max_tokens=1000
            )

            response_text = response.choices[0].message.content.strip()
            logger.info(f"📥 Received response from EURI Vision")
            logger.info(f"Raw response (first 500 chars): {response_text[:500]}")

            # Extract and parse JSON
            response_text = self._extract_json_from_response(response_text)
            event_data = json.loads(response_text)

            if "error" in event_data:
                logger.warning(f"⚠️ EURI: No event found in image")
                return None

            logger.info(f"✅ EURI successfully extracted event: {event_data.get('title')}")
            return event_data

        except Exception as e:
            logger.error(f"❌ EURI Vision failed: {type(e).__name__}: {str(e)}")
            return None

    async def _extract_with_openai(self, image_bytes: bytes) -> Optional[Dict[str, Any]]:
        """Extract events using OpenAI GPT-4 Vision."""
        logger.info("🔄 Attempting OpenAI Vision extraction...")
        logger.info(f"Using model: {settings.OPENAI_MODEL}")

        try:
            # Convert image to base64
            base64_image = base64.b64encode(image_bytes).decode('utf-8')

            response = openai_client.chat.completions.create(
                model=settings.OPENAI_MODEL,
                messages=[
                    {
                        "role": "user",
                        "content": [
                            {"type": "text", "text": self._create_prompt()},
                            {
                                "type": "image_url",
                                "image_url": {
                                    "url": f"data:image/jpeg;base64,{base64_image}"
                                }
                            }
                        ]
                    }
                ],
                max_tokens=2000  # Increased for multiple events
            )

            response_text = response.choices[0].message.content.strip()
            logger.info(f"📥 Received response from OpenAI Vision")
            logger.info(f"Raw response (first 1000 chars): {response_text[:1000]}")

            # Extract and parse JSON
            response_text = self._extract_json_from_response(response_text)
            result = json.loads(response_text)

            if "error" in result or not result.get("events"):
                logger.warning(f"⚠️ OpenAI: No events found in image")
                return None

            events_count = len(result["events"])
            logger.info(f"✅ OpenAI successfully extracted {events_count} event(s)")
            for i, event in enumerate(result["events"], 1):
                logger.info(f"  Event {i}: {event.get('title')}")

            return result

        except Exception as e:
            logger.error(f"❌ OpenAI Vision failed: {type(e).__name__}: {str(e)}")
            return None

    async def _extract_with_gemini(self, image: Image.Image) -> Optional[Dict[str, Any]]:
        """Extract events using Google Gemini Vision."""
        logger.info("📤 Attempting Gemini Vision extraction...")
        logger.info(f"Using model: {settings.GOOGLE_MODEL}")

        try:
            response = self.model.generate_content([self._create_prompt(), image])
            logger.info("📥 Received response from Gemini Vision")

            response_text = response.text.strip()
            logger.info(f"Raw response (first 1000 chars): {response_text[:1000]}")

            # Extract and parse JSON
            response_text = self._extract_json_from_response(response_text)
            result = json.loads(response_text)

            if "error" in result or not result.get("events"):
                logger.warning(f"⚠️ Gemini: No events found in image")
                return None

            events_count = len(result["events"])
            logger.info(f"✅ Gemini successfully extracted {events_count} event(s)")
            for i, event in enumerate(result["events"], 1):
                logger.info(f"  Event {i}: {event.get('title')}")

            return result

        except Exception as e:
            # Check if it's a quota error
            if "ResourceExhausted" in type(e).__name__ or "429" in str(e):
                logger.warning(f"⚠️ Gemini quota exceeded, will try OpenAI fallback")
                raise  # Re-raise to trigger fallback
            logger.error(f"❌ Gemini Vision failed: {type(e).__name__}: {str(e)}")
            return None

    async def extract_event_from_image(self, image_bytes: bytes) -> Optional[Dict[str, Any]]:
        """
        Extract calendar event information from an image.
        Tries Gemini → OpenAI fallback chain.

        Args:
            image_bytes: Raw image bytes

        Returns:
            Dictionary with event details or None if extraction fails
        """
        logger.info("=" * 80)
        logger.info("🤖 VISION AI PROCESSING")
        logger.info(f"Image size: {len(image_bytes)} bytes")

        try:
            # Open and process image
            logger.info("Opening image with PIL...")
            image = Image.open(io.BytesIO(image_bytes))
            logger.info(f"✅ Image opened: {image.format}, {image.size}, {image.mode}")

            # Try Gemini first
            try:
                logger.info("Trying Gemini Vision API...")
                event_data = await self._extract_with_gemini(image)
                if event_data:
                    logger.info("✅ Gemini extraction successful!")
                    logger.info("=" * 80)
                    return event_data
                else:
                    logger.warning("⚠️ Gemini returned no data, trying OpenAI fallback...")
                    event_data = await self._extract_with_openai(image_bytes)
                    if event_data:
                        logger.info("=" * 80)
                        return event_data
            except Exception as e:
                # Check if it's a quota error - if so, try OpenAI fallback
                error_message = str(e)
                error_type = type(e).__name__

                if "ResourceExhausted" in error_type or "429" in error_message or "quota" in error_message.lower():
                    logger.warning("⚠️ Gemini quota exceeded or rate limited!")
                    logger.warning(f"Error: {error_type}: {error_message[:200]}")
                    logger.warning("🔄 Trying OpenAI fallback...")

                    try:
                        event_data = await self._extract_with_openai(image_bytes)
                        if event_data:
                            logger.info("✅ OpenAI fallback successful!")
                            logger.info("=" * 80)
                            return event_data
                        else:
                            logger.error("❌ OpenAI fallback returned no data")
                    except Exception as openai_error:
                        logger.error(f"❌ OpenAI fallback also failed: {type(openai_error).__name__}: {str(openai_error)[:200]}")
                else:
                    logger.error(f"❌ Gemini error (not quota): {error_type}: {error_message[:200]}")
                    logger.warning("🔄 Trying OpenAI fallback anyway...")
                    try:
                        event_data = await self._extract_with_openai(image_bytes)
                        if event_data:
                            logger.info("=" * 80)
                            return event_data
                    except Exception as openai_error:
                        logger.error(f"❌ OpenAI fallback failed: {type(openai_error).__name__}: {str(openai_error)[:200]}")

            logger.warning("⚠️ All vision AI attempts failed")
            logger.info("=" * 80)
            return None

        except Exception as e:
            logger.error(f"❌ Error processing image")
            logger.error(f"Exception type: {type(e).__name__}")
            logger.error(f"Exception message: {str(e)}")
            logger.error(f"Full traceback:", exc_info=True)
            logger.error("=" * 80)
            return None


# Global instance
gemini_service = GeminiVisionService()
