import React from 'react';
import './Navigation.css';

interface NavigationProps {
  currentView: string;
  onViewChange: (view: string) => void;
}

const Navigation: React.FC<NavigationProps> = ({ currentView, onViewChange }) => {
  const menuItems = [
    { id: 'dashboard', icon: '🏠', label: 'Dashboard' },
    { id: 'calendar', icon: '📅', label: 'Calendar' },
    { id: 'tasks', icon: '✓', label: 'Tasks & Chores' },
    { id: 'family', icon: '👥', label: 'Family' },
    { id: 'insights', icon: '🤖', label: 'AI Insights' },
    { id: 'integrations', icon: '🔗', label: 'Integrations' },
  ];

  return (
    <nav className="navigation">
      <div className="nav-header">
        <h1 className="nav-logo">🗓️ CoupleCal</h1>
        <p className="nav-tagline">AI-Powered Family Scheduling</p>
      </div>

      <div className="nav-menu">
        {menuItems.map((item) => (
          <button
            key={item.id}
            className={`nav-item ${currentView === item.id ? 'active' : ''}`}
            onClick={() => onViewChange(item.id)}
          >
            <span className="nav-icon">{item.icon}</span>
            <span className="nav-label">{item.label}</span>
          </button>
        ))}
      </div>

      <div className="nav-footer">
        <div className="user-profile">
          <div className="user-avatar">👨</div>
          <div className="user-info">
            <h4>John Doe</h4>
            <p>Family Admin</p>
          </div>
        </div>
        <button className="settings-btn">⚙️ Settings</button>
      </div>
    </nav>
  );
};

export default Navigation;
