// services/api.js
import axios from 'axios';

// Base API URL from environment or default
const API_BASE_URL = process.env.BACKEND_API_URL || 'http://localhost:8000/api/v1';

// Create axios instance with defaults
const api = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    'Content-Type': 'application/json',
  },
});

// Add request interceptor to include auth token
api.interceptors.request.use(
  (config) => {
    const token = localStorage.getItem('access_token');
    if (token) {
      config.headers.Authorization = `Bearer ${token}`;
    }
    return config;
  },
  (error) => {
    return Promise.reject(error);
  }
);

// Re-authentication logic if token expires
api.interceptors.response.use(
  (response) => {
    return response;
  },
  async (error) => {
    if (error.response?.status === 401) {
      // Token expired, try to refresh or redirect to login
      localStorage.removeItem('access_token');
      localStorage.removeItem('refresh_token');
      // Optionally redirect to login page
      // window.location.href = '/login';
    }
    return Promise.reject(error);
  }
);

// AUTHENTICATION ENDPOINTS
export const authAPI = {
  register: (userData) => api.post('/auth/register', userData),
  login: (email, password) => api.post('/auth/login', { email, password }),
  logout: () => api.post('/auth/logout'),
  getProfile: () => api.get('/auth/profile'),
  updateProfile: (userData) => api.put('/auth/profile', userData),
};

// TODO ENDPOINTS
export const todosAPI = {
  getTodos: (filters = {}) => {
    const params = new URLSearchParams();
    Object.keys(filters).forEach(key => {
      if (filters[key] !== undefined && filters[key] !== null) {
        params.append(key, filters[key]);
      }
    });
    return api.get(`/todos?${params.toString()}`);
  },
  createTodo: (todoData) => api.post('/todos', todoData),
  getTodo: (id) => api.get(`/todos/${id}`),
  updateTodo: (id, todoData) => api.put(`/todos/${id}`, todoData),
  completeTodo: (id, completed) => api.patch(`/todos/${id}/complete`, { completed }),
  deleteTodo: (id) => api.delete(`/todos/${id}`),
  searchTodos: (query, limit = 20) => {
    const params = new URLSearchParams({ q: query, limit: limit.toString() });
    return api.get(`/todos/search?${params.toString()}`);
  },
};

// AI ENDPOINTS (for Phase III)
export const aiAPI = {
  processCommand: (command, language = 'en') => 
    api.post('/ai/todos', { command, language }),
  getSuggestions: (type = 'all') => 
    api.get(`/ai/suggestions${type ? `?type=${type}` : ''}`),
  processVoice: (audioData, language = 'en') => 
    api.post('/ai/voice', { audioData, language }),
};

export default api;