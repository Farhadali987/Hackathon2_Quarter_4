/**
 * API service for backend communication.
 * Handles all HTTP requests to the backend API.
 */

import axios, { AxiosInstance } from 'axios';

const API_URL = process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000';
const API_TIMEOUT = parseInt(process.env.NEXT_PUBLIC_API_TIMEOUT || '30000');

class ApiService {
  private client: AxiosInstance;

  constructor() {
    this.client = axios.create({
      baseURL: API_URL,
      timeout: API_TIMEOUT,
      headers: {
        'Content-Type': 'application/json',
      },
    });

    // Add request interceptor to include JWT token
    this.client.interceptors.request.use(
      (config) => {
        const token = this.getAuthToken();
        if (token) {
          config.headers.Authorization = `Bearer ${token}`;
        }
        return config;
      },
      (error) => Promise.reject(error)
    );

    // Add response interceptor for error handling
    this.client.interceptors.response.use(
      (response) => response,
      (error) => {
        if (error.response?.status === 401) {
          // Handle unauthorized - redirect to login
          this.handleUnauthorized();
        }
        return Promise.reject(error);
      }
    );
  }

  private getAuthToken(): string | null {
    if (typeof window !== 'undefined') {
      return localStorage.getItem('auth_token');
    }
    return null;
  }

  private handleUnauthorized(): void {
    if (typeof window !== 'undefined') {
      localStorage.removeItem('auth_token');
      window.location.href = '/signin';
    }
  }

  /**
   * Send a chat message to the backend.
   */
  async sendMessage(message: string, conversationId?: string) {
    const response = await this.client.post('/api/chat', {
      message,
      conversation_id: conversationId || null,
    });
    return response.data;
  }

  /**
   * Get conversation history.
   */
  async getConversationHistory(conversationId: string, limit = 50, offset = 0) {
    const response = await this.client.get(
      `/api/conversations/${conversationId}/history`,
      {
        params: { limit, offset },
      }
    );
    return response.data;
  }

  /**
   * Health check endpoint.
   */
  async healthCheck() {
    const response = await this.client.get('/api/health');
    return response.data;
  }
}

export const apiService = new ApiService();
