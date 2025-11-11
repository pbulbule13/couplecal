import React, { useState, useEffect } from 'react';
import './App.css';
import Navigation from './components/Navigation';
import Dashboard from './components/Dashboard';
import CalendarView from './components/CalendarView';
import { authAPI } from './services/api';

function App() {
  const [currentView, setCurrentView] = useState('dashboard');
  const [isAuthenticated, setIsAuthenticated] = useState(false);

  // Auto-login for development
  useEffect(() => {
    const autoLogin = async () => {
      try {
        // Always clear and get fresh token to avoid 401 errors
        localStorage.removeItem('token');
        console.log('🔐 Auto-logging in with test credentials...');
        const response = await authAPI.login({
          username: 'test@couple.com',
          password: 'password123'
        });
        localStorage.setItem('token', response.access_token);
        setIsAuthenticated(true);
        console.log('✅ Auto-login successful! Token:', response.access_token.substring(0, 20) + '...');
      } catch (error) {
        console.error('❌ Auto-login failed:', error);
      }
    };
    autoLogin();
  }, []);

  const renderView = () => {
    switch (currentView) {
      case 'dashboard':
        return <Dashboard userName="John" />;
      case 'calendar':
        return <CalendarView />;
      case 'tasks':
        return (
          <div style={{ padding: '30px' }}>
            <h1 style={{ fontSize: '2rem', color: '#333' }}>✓ Tasks & Chores</h1>
            <p style={{ color: '#666', marginBottom: '30px' }}>Manage family tasks and chores</p>
            <div style={{ background: 'white', padding: '30px', borderRadius: '16px' }}>
              <p>Task management coming soon...</p>
            </div>
          </div>
        );
      case 'family':
        return (
          <div style={{ padding: '30px' }}>
            <h1 style={{ fontSize: '2rem', color: '#333' }}>👥 Family Members</h1>
            <p style={{ color: '#666', marginBottom: '30px' }}>Manage your family members</p>
            <div style={{ background: 'white', padding: '30px', borderRadius: '16px' }}>
              <p>Family management coming soon...</p>
            </div>
          </div>
        );
      case 'insights':
        return (
          <div style={{ padding: '30px' }}>
            <h1 style={{ fontSize: '2rem', color: '#333' }}>🤖 AI Insights</h1>
            <p style={{ color: '#666', marginBottom: '30px' }}>Smart suggestions and analytics</p>
            <div style={{ background: 'white', padding: '30px', borderRadius: '16px' }}>
              <p>AI insights coming soon...</p>
            </div>
          </div>
        );
      case 'integrations':
        return (
          <div style={{ padding: '30px' }}>
            <h1 style={{ fontSize: '2rem', color: '#333' }}>🔗 Integrations</h1>
            <p style={{ color: '#666', marginBottom: '30px' }}>Connect with Google Calendar, Outlook, and more</p>
            <div style={{ background: 'white', padding: '30px', borderRadius: '16px' }}>
              <p>Calendar integrations coming soon...</p>
            </div>
          </div>
        );
      default:
        return <Dashboard userName="John" />;
    }
  };

  return (
    <div className="app-layout">
      <Navigation currentView={currentView} onViewChange={setCurrentView} />
      <main className="main-content">
        {renderView()}
      </main>
    </div>
  );
}

export default App;
