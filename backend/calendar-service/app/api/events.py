from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, and_
from sqlalchemy.orm import selectinload
from typing import List
from datetime import datetime, timedelta
from uuid import UUID

from app.db.database import get_db
from app.models.user import User
from app.models.event import Event, EventAttendee, AttendeeRole
from app.schemas.event import EventCreate, EventUpdate, EventResponse
from app.core.security import get_current_user

router = APIRouter(prefix="/api/events", tags=["events"])


@router.post("", response_model=EventResponse, status_code=status.HTTP_201_CREATED)
async def create_event(
    event_data: EventCreate,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    """Create a new calendar event"""

    # Create event
    event = Event(
        family_id=current_user.family_id,
        created_by=current_user.id,
        title=event_data.title,
        description=event_data.description,
        location=event_data.location,
        start_time=event_data.start_time,
        end_time=event_data.end_time,
        event_type=event_data.event_type,
    )
    db.add(event)
    await db.flush()

    # Add creator as organizer
    organizer = EventAttendee(
        event_id=event.id, user_id=current_user.id, role=AttendeeRole.ORGANIZER
    )
    db.add(organizer)

    # Add other attendees
    for attendee_id in event_data.attendee_ids:
        if attendee_id != current_user.id:
            attendee = EventAttendee(
                event_id=event.id, user_id=attendee_id, role=AttendeeRole.PARTICIPANT
            )
            db.add(attendee)

    await db.commit()
    await db.refresh(event)

    # Load attendees
    result = await db.execute(
        select(Event).where(Event.id == event.id).options(selectinload(Event.attendees))
    )
    event = result.scalar_one()

    return event


@router.get("", response_model=List[EventResponse])
async def get_events(
    start_date: datetime = Query(None, description="Filter by start date"),
    end_date: datetime = Query(None, description="Filter by end date"),
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    """Get all events for the user's family"""

    # Build query
    query = select(Event).where(Event.family_id == current_user.family_id)

    # Apply date filters ONLY if explicitly provided
    if start_date:
        query = query.where(Event.start_time >= start_date)
    if end_date:
        query = query.where(Event.end_time <= end_date)

    # Return ALL events if no date filters provided (changed from default current month filter)
    # This ensures events extracted from images with any date will be visible

    query = query.options(selectinload(Event.attendees)).order_by(Event.start_time)

    result = await db.execute(query)
    events = result.scalars().all()

    return events


@router.get("/{event_id}", response_model=EventResponse)
async def get_event(
    event_id: UUID,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    """Get a specific event"""

    result = await db.execute(
        select(Event)
        .where(and_(Event.id == event_id, Event.family_id == current_user.family_id))
        .options(selectinload(Event.attendees))
    )
    event = result.scalar_one_or_none()

    if not event:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Event not found")

    return event


@router.put("/{event_id}", response_model=EventResponse)
async def update_event(
    event_id: UUID,
    event_data: EventUpdate,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    """Update an event"""

    result = await db.execute(
        select(Event).where(and_(Event.id == event_id, Event.family_id == current_user.family_id))
    )
    event = result.scalar_one_or_none()

    if not event:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Event not found")

    # Update fields
    update_data = event_data.dict(exclude_unset=True)
    for field, value in update_data.items():
        setattr(event, field, value)

    await db.commit()
    await db.refresh(event)

    # Load attendees
    result = await db.execute(
        select(Event).where(Event.id == event.id).options(selectinload(Event.attendees))
    )
    event = result.scalar_one()

    return event


@router.delete("/{event_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_event(
    event_id: UUID,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    """Delete an event"""

    result = await db.execute(
        select(Event).where(and_(Event.id == event_id, Event.family_id == current_user.family_id))
    )
    event = result.scalar_one_or_none()

    if not event:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Event not found")

    await db.delete(event)
    await db.commit()

    return None
