import axios from 'axios';

const CALENDAR_API = 'http://localhost:8001';
const AI_AGENT_API = 'http://localhost:8002';
const IMAGE_API = 'http://localhost:8003';

const api = axios.create({
  baseURL: CALENDAR_API,
});

// Add auth token to requests
api.interceptors.request.use((config) => {
  const token = localStorage.getItem('token');
  if (token) {
    config.headers.Authorization = `Bearer ${token}`;
  }
  return config;
});

export interface UserRegister {
  email: string;
  password: string;
  first_name: string;
  last_name: string;
  role: 'husband' | 'wife' | 'child' | 'caregiver';
  family_name?: string;
}

export interface UserLogin {
  username: string;
  password: string;
}

export interface Event {
  id?: string;
  title: string;
  description?: string;
  location?: string;
  start_time: string;
  end_time: string;
  event_type?: string;
  attendee_ids?: string[];
}

export const authAPI = {
  register: async (data: UserRegister) => {
    const response = await api.post('/api/auth/register', data);
    return response.data;
  },

  login: async (data: UserLogin) => {
    const response = await api.post('/api/auth/login', data, {
      headers: { 'Content-Type': 'application/x-www-form-urlencoded' },
    });
    return response.data;
  },

  getCurrentUser: async () => {
    const response = await api.get('/api/auth/me');
    return response.data;
  },
};

export const eventsAPI = {
  getEvents: async (start_date?: string, end_date?: string) => {
    const params = new URLSearchParams();
    if (start_date) params.append('start_date', start_date);
    if (end_date) params.append('end_date', end_date);

    const response = await api.get(`/api/events?${params.toString()}`);
    return response.data;
  },

  createEvent: async (event: Event) => {
    const response = await api.post('/api/events', event);
    return response.data;
  },

  updateEvent: async (id: string, event: Partial<Event>) => {
    const response = await api.put(`/api/events/${id}`, event);
    return response.data;
  },

  deleteEvent: async (id: string) => {
    await api.delete(`/api/events/${id}`);
  },
};

export const aiAgentAPI = {
  extractEvent: async (command: string) => {
    const response = await axios.post(`${AI_AGENT_API}/api/agent/extract-event`, {
      command,
    });
    return response.data;
  },

  createEventFromCommand: async (command: string, token: string) => {
    const response = await axios.post(`${AI_AGENT_API}/api/agent/create-event`, {
      command,
      token,
    });
    return response.data;
  },

  chat: async (command: string) => {
    const response = await axios.post(`${AI_AGENT_API}/api/agent/chat`, {
      command,
    });
    return response.data;
  },
};

export const imageAPI = {
  uploadImage: async (file: File) => {
    const formData = new FormData();
    formData.append('file', file);

    // Don't send authorization header for extract-only endpoint (demo mode)
    const response = await axios.post(
      `${IMAGE_API}/api/images/extract-only`,
      formData,
      {
        headers: {
          'Content-Type': 'multipart/form-data',
        },
      }
    );
    return response.data;
  },

  processImageToEvent: async (file: File) => {
    const token = localStorage.getItem('token');
    const formData = new FormData();
    formData.append('file', file);

    const response = await axios.post(
      `${IMAGE_API}/api/images/process`,
      formData,
      {
        headers: {
          'Content-Type': 'multipart/form-data',
          'Authorization': `Bearer ${token}`,
        },
      }
    );
    return response.data;
  },
};

export default api;
