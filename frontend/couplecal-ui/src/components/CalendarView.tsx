import React, { useState, useEffect } from 'react';
import { Calendar, momentLocalizer } from 'react-big-calendar';
import moment from 'moment';
import 'react-big-calendar/lib/css/react-big-calendar.css';
import { eventsAPI } from '../services/api';

const localizer = momentLocalizer(moment);

interface CalendarEvent {
  id: string;
  title: string;
  start: Date;
  end: Date;
  description?: string;
  location?: string;
}

const CalendarView: React.FC = () => {
  const [events, setEvents] = useState<CalendarEvent[]>([]);
  const [loading, setLoading] = useState(true);

  const loadEvents = async () => {
    try {
      setLoading(true);
      const data = await eventsAPI.getEvents();
      const calendarEvents: CalendarEvent[] = data.map((event: any) => ({
        id: event.id,
        title: event.title,
        start: new Date(event.start_time),
        end: new Date(event.end_time),
        description: event.description,
        location: event.location,
      }));
      setEvents(calendarEvents);
    } catch (error) {
      console.error('Failed to load events:', error);
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    loadEvents();
  }, []);

  const handleSelectEvent = async (event: CalendarEvent) => {
    const eventDetails =
      `Event: ${event.title}\n\n` +
      `Description: ${event.description || 'N/A'}\n` +
      `Location: ${event.location || 'N/A'}\n` +
      `Start: ${event.start.toLocaleString()}\n` +
      `End: ${event.end.toLocaleString()}\n\n` +
      `Would you like to delete this event?`;

    const shouldDelete = window.confirm(eventDetails);

    if (shouldDelete) {
      try {
        await eventsAPI.deleteEvent(event.id);
        alert('Event deleted successfully!');
        loadEvents(); // Reload events
      } catch (error) {
        console.error('Failed to delete event:', error);
        alert('Failed to delete event. Please try again.');
      }
    }
  };

  return (
    <div style={{ padding: '30px', height: 'calc(100vh - 60px)' }}>
      <div style={{ marginBottom: '20px' }}>
        <h1 style={{ fontSize: '2rem', color: '#333', marginBottom: '10px' }}>📅 Calendar</h1>
        <p style={{ color: '#666' }}>View and manage your family's schedule. Click on events to view details or delete.</p>
      </div>
      <div style={{ background: 'white', padding: '20px', borderRadius: '16px', height: 'calc(100% - 100px)' }}>
        {loading ? (
          <div style={{ textAlign: 'center', padding: '50px', color: '#666' }}>
            Loading events...
          </div>
        ) : (
          <Calendar
            localizer={localizer}
            events={events}
            startAccessor="start"
            endAccessor="end"
            style={{ height: '100%' }}
            selectable
            onSelectEvent={handleSelectEvent}
          />
        )}
      </div>
    </div>
  );
};

export default CalendarView;
