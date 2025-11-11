import React, { useState, useRef, useEffect } from 'react';
import moment from 'moment';
import { Calendar, momentLocalizer } from 'react-big-calendar';
import 'react-big-calendar/lib/css/react-big-calendar.css';
import './Dashboard.css';
import { imageAPI, eventsAPI } from '../services/api';

const localizer = momentLocalizer(moment);

interface DashboardProps {
  userName: string;
  onRefreshEvents?: () => void;
}

interface CalendarEvent {
  id: string;
  title: string;
  start: Date;
  end: Date;
  description?: string;
  location?: string;
  event_type?: string;
}

const Dashboard: React.FC<DashboardProps> = ({ userName, onRefreshEvents }) => {
  const [events, setEvents] = useState<CalendarEvent[]>([]);
  const [isProcessingImage, setIsProcessingImage] = useState(false);
  const [extractedEvents, setExtractedEvents] = useState<any[]>([]);
  const [showExtractedEvents, setShowExtractedEvents] = useState(false);
  const [isRecording, setIsRecording] = useState(false);
  const [showQuickAdd, setShowQuickAdd] = useState(false);
  const [quickEventTitle, setQuickEventTitle] = useState('');
  const [quickEventTime, setQuickEventTime] = useState('');
  const [calendarKey, setCalendarKey] = useState(0);

  const fileInputRef = useRef<HTMLInputElement>(null);

  const loadEvents = async () => {
    try {
      const data = await eventsAPI.getEvents();
      console.log('📅 Loaded events from API:', data);
      const calendarEvents: CalendarEvent[] = data.map((event: any) => ({
        id: event.id,
        title: event.title,
        start: new Date(event.start_time),
        end: new Date(event.end_time),
        description: event.description,
        location: event.location,
        event_type: event.event_type,
      }));
      console.log('📅 Processed calendar events:', calendarEvents);
      setEvents(calendarEvents);
      setCalendarKey(prev => prev + 1);
      console.log('🔄 Calendar key updated to force re-render');
    } catch (error) {
      console.error('❌ Failed to load events:', error);
    }
  };

  useEffect(() => {
    loadEvents();
    const interval = setInterval(loadEvents, 30000);
    return () => clearInterval(interval);
  }, []);

  const getTodayEvents = () => {
    const today = new Date();
    return events.filter(event => {
      const eventDate = new Date(event.start);
      return eventDate.toDateString() === today.toDateString();
    }).sort((a, b) => a.start.getTime() - b.start.getTime());
  };

  const getUpcomingEvents = () => {
    const today = new Date();
    const nextWeek = new Date(today.getTime() + 7 * 24 * 60 * 60 * 1000);
    return events
      .filter(event => {
        const eventDate = new Date(event.start);
        return eventDate >= today && eventDate <= nextWeek;
      })
      .sort((a, b) => a.start.getTime() - b.start.getTime())
      .slice(0, 5);
  };

  const handleImageUpload = async (event: React.ChangeEvent<HTMLInputElement>) => {
    const file = event.target.files?.[0];
    if (!file) return;

    setIsProcessingImage(true);
    try {
      const result = await imageAPI.uploadImage(file);
      if (result.success && result.events && result.events.length > 0) {
        setExtractedEvents(result.events);
        setShowExtractedEvents(true);
      } else {
        alert(result.message || 'No events found in image');
      }
    } catch (error) {
      console.error('Error processing image:', error);
      alert('Failed to process image');
    } finally {
      setIsProcessingImage(false);
      if (fileInputRef.current) {
        fileInputRef.current.value = '';
      }
    }
  };

  const handleAddAllExtractedEvents = async () => {
    console.log('📸 Adding extracted events:', extractedEvents);
    let successCount = 0;
    for (const evt of extractedEvents) {
      try {
        console.log('➕ Creating event:', evt.title, 'at', evt.start_time);
        const eventPayload = {
          title: evt.title,
          description: evt.description || '',
          location: evt.location || '',
          start_time: evt.start_time,
          end_time: evt.end_time,
          event_type: evt.event_type || 'other',
          attendee_ids: [],
        };
        console.log('📦 Event payload:', eventPayload);
        await eventsAPI.createEvent(eventPayload);
        successCount++;
        console.log(`✅ Created event ${successCount}/${extractedEvents.length}`);
      } catch (err) {
        console.error(`❌ Failed to create event "${evt.title}":`, err);
      }
    }

    if (successCount > 0) {
      console.log(`✅ Successfully added ${successCount} event(s). Reloading events...`);
      setShowExtractedEvents(false);
      setExtractedEvents([]);
      await loadEvents();
      console.log('🔄 Events reloaded. Current event count:', events.length);
      alert(`Successfully added ${successCount} event(s)!`);
      if (onRefreshEvents) onRefreshEvents();
    } else {
      console.warn('⚠️ No events were successfully added');
    }
  };

  const handleVoiceInput = () => {
    setIsRecording(!isRecording);
    if (!isRecording) {
      if ('webkitSpeechRecognition' in window || 'SpeechRecognition' in window) {
        const SpeechRecognition = (window as any).webkitSpeechRecognition || (window as any).SpeechRecognition;
        const recognition = new SpeechRecognition();
        recognition.continuous = false;
        recognition.interimResults = false;

        recognition.onresult = (event: any) => {
          const transcript = event.results[0][0].transcript;
          setIsRecording(false);
          alert(`Voice input received: "${transcript}"\n\nVoice AI integration coming soon!`);
        };

        recognition.onerror = () => {
          setIsRecording(false);
          alert('Voice recognition error. Please try again.');
        };

        recognition.start();
      } else {
        alert('Voice recognition not supported in this browser');
        setIsRecording(false);
      }
    }
  };

  const handleQuickAddEvent = async (e: React.FormEvent) => {
    e.preventDefault();
    if (!quickEventTitle) return;

    try {
      const startTime = quickEventTime ? new Date(quickEventTime) : new Date();
      const endTime = new Date(startTime.getTime() + 3600000);

      await eventsAPI.createEvent({
        title: quickEventTitle,
        description: '',
        location: '',
        start_time: startTime.toISOString(),
        end_time: endTime.toISOString(),
        event_type: 'other',
        attendee_ids: [],
      });

      setQuickEventTitle('');
      setQuickEventTime('');
      setShowQuickAdd(false);
      loadEvents();
      alert('Event added successfully!');
    } catch (error) {
      alert('Failed to add event');
    }
  };

  const handleSetReminder = () => {
    alert('Set Reminder feature coming soon!\n\nYou will be able to set reminders for events and tasks.');
  };

  const todayEvents = getTodayEvents();
  const upcomingEvents = getUpcomingEvents();

  return (
    <div className="dashboard">
      <div className="dashboard-header">
        <h1>Welcome, {userName}! 👋</h1>
        <p className="date">{moment().format('dddd, MMMM Do YYYY')}</p>
      </div>

      <div className="main-container">
        {/* Column 1: Today's Calendar - Full Height */}
        <div className="todays-events-column">
          <div className="card todays-calendar-card">
            <h3>📅 Today's Schedule</h3>
            <div className="todays-calendar-container">
              <Calendar
                key={`today-calendar-${calendarKey}`}
                localizer={localizer}
                events={events}
                startAccessor="start"
                endAccessor="end"
                view="day"
                views={['day', 'week']}
                onView={() => {}}
                date={new Date()}
                scrollToTime={new Date()}
                getNow={() => new Date()}
                step={30}
                timeslots={2}
                style={{ height: '100%' }}
              />
            </div>
          </div>
        </div>

        {/* Columns 2-4: All Other Content */}
        <div className="right-content">
          {/* Stats Cards */}
          <div className="stats-cards">
            <div className="stat-card">
              <div className="stat-icon">📋</div>
              <div className="stat-info">
                <div className="stat-value">3</div>
                <div className="stat-label">Pending Tasks</div>
              </div>
            </div>
            <div className="stat-card">
              <div className="stat-icon">🔔</div>
              <div className="stat-info">
                <div className="stat-value">2</div>
                <div className="stat-label">Reminders</div>
              </div>
            </div>
          </div>

          {/* Row 2: Quick Actions + Tasks */}
          <div className="main-grid row-2">
        {/* Quick Actions */}
        <div className="card quick-actions-card">
          <h3>⚡ Quick Actions</h3>
          <div className="quick-actions">
            <button
              className="quick-action-btn scan"
              onClick={() => fileInputRef.current?.click()}
              disabled={isProcessingImage}
            >
              <span className="action-icon">📸</span>
              <span className="action-label">{isProcessingImage ? 'Processing...' : 'Scan Calendar'}</span>
            </button>
            <input
              ref={fileInputRef}
              type="file"
              accept="image/*"
              onChange={handleImageUpload}
              style={{ display: 'none' }}
            />

            <button
              className={`quick-action-btn voice ${isRecording ? 'recording' : ''}`}
              onClick={handleVoiceInput}
            >
              <span className="action-icon">🎤</span>
              <span className="action-label">{isRecording ? 'Listening...' : 'Voice Command'}</span>
            </button>

            <button
              className="quick-action-btn add"
              onClick={() => setShowQuickAdd(!showQuickAdd)}
            >
              <span className="action-icon">➕</span>
              <span className="action-label">Add Event</span>
            </button>

            <button className="quick-action-btn reminder" onClick={handleSetReminder}>
              <span className="action-icon">🔔</span>
              <span className="action-label">Set Reminder</span>
            </button>
          </div>
        </div>

        {/* Tasks */}
        <div className="card tasks-card">
          <h3>✅ Today's Tasks</h3>
          <div className="tasks-list">
            <div className="task-item">
              <input type="checkbox" id="task1" />
              <label htmlFor="task1">
                <h4>Grocery Shopping</h4>
                <p>Buy items for dinner party</p>
              </label>
            </div>
            <div className="task-item">
              <input type="checkbox" id="task2" />
              <label htmlFor="task2">
                <h4>Call Insurance</h4>
                <p>Policy renewal discussion</p>
              </label>
            </div>
            <div className="task-item">
              <input type="checkbox" id="task3" />
              <label htmlFor="task3">
                <h4>Kids Homework</h4>
                <p>Help with math assignment</p>
              </label>
            </div>
          </div>
        </div>
      </div>

      {/* Row 3: AI Insights */}
      <div className="main-grid row-3">
        {/* AI Insights */}
        <div className="card insights-card">
          <h3>💡 AI Insights</h3>
          <div className="insights-list">
            <div className="insight-item">
              <span className="insight-icon">🚗</span>
              <p>Traffic is light. Leave at 3:30 PM for school pickup.</p>
            </div>
            <div className="insight-item">
              <span className="insight-icon">🌤️</span>
              <p>Clear weather tomorrow. Perfect for outdoor activities!</p>
            </div>
            <div className="insight-item">
              <span className="insight-icon">⏰</span>
              <p>You have 3 events tomorrow. Plan your day ahead!</p>
            </div>
          </div>
        </div>
      </div>

      {/* Full-Height Calendar */}
      <div className="calendar-section">
        <div className="card calendar-card">
          <h3>📆 Calendar View</h3>
          <div className="calendar-container">
            <Calendar
              key={`full-calendar-${calendarKey}`}
              localizer={localizer}
              events={events}
              startAccessor="start"
              endAccessor="end"
              style={{ height: 600 }}
              views={['month', 'week', 'day']}
              defaultView="week"
            />
          </div>
        </div>
      </div>

          {/* Dynamic Cards */}
          <div className="main-grid dynamic-cards">
            {/* Quick Add Form */}
            {showQuickAdd && (
              <div className="card quick-add-form-card">
                <div className="card-header">
                  <h3>Quick Add Event</h3>
                  <button onClick={() => setShowQuickAdd(false)} className="close-btn">✕</button>
                </div>
                <form onSubmit={handleQuickAddEvent}>
                  <input
                    type="text"
                    placeholder="Event title"
                    value={quickEventTitle}
                    onChange={(e) => setQuickEventTitle(e.target.value)}
                    required
                  />
                  <input
                    type="datetime-local"
                    value={quickEventTime}
                    onChange={(e) => setQuickEventTime(e.target.value)}
                  />
                  <div className="form-buttons">
                    <button type="submit" className="btn-primary">Add Event</button>
                    <button type="button" onClick={() => setShowQuickAdd(false)} className="btn-secondary">Cancel</button>
                  </div>
                </form>
              </div>
            )}

            {/* Extracted Events */}
            {showExtractedEvents && extractedEvents.length > 0 && (
              <div className="card extracted-events-card">
                <div className="card-header">
                  <h3>📸 Extracted Events ({extractedEvents.length})</h3>
                  <button onClick={() => setShowExtractedEvents(false)} className="close-btn">✕</button>
                </div>
                <div className="extracted-list">
                  {extractedEvents.slice(0, 5).map((evt, idx) => (
                    <div key={idx} className="extracted-item">
                      <div className="extracted-title">{evt.title}</div>
                      <div className="extracted-time">{moment(evt.start_time).format('MMM D, HH:mm')}</div>
                    </div>
                  ))}
                  {extractedEvents.length > 5 && (
                    <div className="more-count">+{extractedEvents.length - 5} more</div>
                  )}
                </div>
                <button onClick={handleAddAllExtractedEvents} className="btn-add-all">
                  Add All {extractedEvents.length} Events
                </button>
              </div>
            )}
          </div>
        </div>
      </div>
    </div>
  );
};

export default Dashboard;
