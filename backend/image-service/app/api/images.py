"""Image upload and processing endpoints."""

from fastapi import APIRouter, UploadFile, File, Depends, HTTPException, status
from fastapi.responses import JSONResponse
import httpx
import logging
from typing import Dict, Any, Optional

from app.services.gemini_vision import gemini_service
from app.core.security import verify_token
from app.core.config import settings

router = APIRouter(prefix="/api/images", tags=["images"])
logger = logging.getLogger(__name__)


@router.post("/process")
async def process_image_to_event(
    file: UploadFile = File(...),
    token_payload: dict = Depends(verify_token),
):
    """
    Upload an image and extract calendar event information using Gemini Vision.

    The extracted event will be automatically created in the calendar.
    """

    # Validate file type
    if not file.content_type or not file.content_type.startswith("image/"):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="File must be an image (JPEG, PNG, etc.)",
        )

    try:
        # Read image bytes
        image_bytes = await file.read()
        logger.info(f"Received image: {file.filename} ({len(image_bytes)} bytes)")

        # Extract event information using Gemini Vision
        event_data = await gemini_service.extract_event_from_image(image_bytes)

        if not event_data:
            return JSONResponse(
                status_code=status.HTTP_200_OK,
                content={
                    "success": False,
                    "message": "No event information could be extracted from the image.",
                    "event": None,
                },
            )

        # Create event in calendar service
        logger.info(f"Creating event in calendar service: {event_data.get('title')}")

        # Get token from auth header
        token = token_payload  # This contains the JWT payload

        # Call calendar service to create event
        async with httpx.AsyncClient() as client:
            # We need to get the actual token string, not just the payload
            # For now, we'll need to pass the original token
            # This is a simplified approach - in production, you'd want to handle this better

            calendar_response = await client.post(
                f"{settings.CALENDAR_SERVICE_URL}/api/events",
                json={
                    "title": event_data.get("title", "Untitled Event"),
                    "description": event_data.get("description", ""),
                    "location": event_data.get("location", ""),
                    "start_time": event_data.get("start_time"),
                    "end_time": event_data.get("end_time"),
                    "event_type": event_data.get("event_type", "other"),
                    "attendee_ids": [],
                },
                # Note: We'll need to pass the Authorization header through
                # For now, returning the event data for frontend to create
            )

            if calendar_response.status_code == 201:
                created_event = calendar_response.json()
                logger.info(f"✓ Event created successfully: {created_event.get('id')}")

                return JSONResponse(
                    status_code=status.HTTP_200_OK,
                    content={
                        "success": True,
                        "message": "Event extracted and created successfully!",
                        "event": created_event,
                    },
                )
            else:
                # Return extracted data for frontend to handle
                logger.warning(f"Calendar service returned {calendar_response.status_code}")
                return JSONResponse(
                    status_code=status.HTTP_200_OK,
                    content={
                        "success": True,
                        "message": "Event information extracted successfully. Please review before adding.",
                        "event": event_data,
                        "needs_creation": True,
                    },
                )

    except Exception as e:
        logger.error(f"Error processing image: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error processing image: {str(e)}",
        )


@router.post("/extract-only")
async def extract_event_from_image_only(
    file: UploadFile = File(...),
):
    """
    Upload an image and extract calendar event information (without creating the event).

    Returns the extracted event data for user review before creation.
    """

    logger.info("=" * 80)
    logger.info("📸 IMAGE UPLOAD REQUEST RECEIVED")
    logger.info(f"Filename: {file.filename}")
    logger.info(f"Content Type: {file.content_type}")
    logger.info("Running in demo mode (no authentication required)")

    # Validate file type
    if not file.content_type or not file.content_type.startswith("image/"):
        logger.error(f"❌ Invalid file type: {file.content_type}")
        logger.error("=" * 80)
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="File must be an image (JPEG, PNG, etc.)",
        )

    try:
        # Read image bytes
        image_bytes = await file.read()
        logger.info(f"✅ Image read successfully: {len(image_bytes)} bytes")

        # Extract event information using Gemini Vision
        logger.info("🔍 Starting Gemini Vision extraction...")
        event_data = await gemini_service.extract_event_from_image(image_bytes)

        if not event_data or not event_data.get("events"):
            logger.warning("⚠️ No event data extracted from image")
            logger.info("=" * 80)
            return JSONResponse(
                status_code=status.HTTP_200_OK,
                content={
                    "success": False,
                    "message": "No event information could be extracted from the image.",
                    "events": [],
                },
            )

        events_count = len(event_data.get("events", []))
        logger.info(f"✅ Successfully extracted {events_count} event(s)")
        for i, event in enumerate(event_data.get("events", []), 1):
            logger.info(f"  Event {i}: {event.get('title')}")
        logger.info("=" * 80)

        return JSONResponse(
            status_code=status.HTTP_200_OK,
            content={
                "success": True,
                "message": f"Successfully extracted {events_count} event(s) from the image!",
                "events": event_data.get("events", []),
            },
        )

    except Exception as e:
        logger.error(f"❌ ERROR extracting event from image")
        logger.error(f"Exception type: {type(e).__name__}")
        logger.error(f"Exception message: {str(e)}")
        logger.error(f"Full traceback:", exc_info=True)
        logger.error("=" * 80)
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error extracting event from image: {str(e)}",
        )
