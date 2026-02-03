// Define the Todo interface
interface Todo {
  id: string;
  title: string;
  description: string;
  status: string; // 'pending' or 'completed'
  priority: string;
  dueDate?: string;
  completedAt?: string;
  createdAt: string;
  updatedAt: string;
  userId: string;
}

// API service for handling requests to the FastAPI backend
class ApiService {
  // Connect directly to FastAPI backend
  private baseUrl = process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000';

  // Generic method to make API requests with JWT token
  async request<T>(
    endpoint: string,
    options: RequestInit = {}
  ): Promise<T> {
    const url = `${this.baseUrl}${endpoint}`;

    // Get the token from localStorage
    let token = '';
    if (typeof window !== 'undefined') {
      token = localStorage.getItem('token') || '';
    }

    const config: RequestInit = {
      ...options,
      headers: {
        'Content-Type': 'application/json',
        ...(token ? { 'Authorization': `Bearer ${token}` } : {}),
        ...options.headers,
      },
    };

    try {
      const response = await fetch(url, config);

      // Handle 401 Unauthorized - possibly token expired
      if (response.status === 401) {
        if (typeof window !== 'undefined') {
          localStorage.removeItem('token');
        }
        throw new Error('Authentication failed. Please log in again.');
      }

      if (!response.ok) {
        const errorData = await response.json().catch(() => ({}));
        throw new Error(errorData.detail || errorData.message || `HTTP error! status: ${response.status}`);
      }

      // Handle 204 No Content responses
      if (response.status === 204) {
        return {} as T;
      }

      return response.json();
    } catch (error) {
      console.error(`API request failed for ${url}:`, error);
      throw error;
    }
  }

  // Auth methods
  async register(email: string, password: string) {
    return this.request('/api/auth/register', {
      method: 'POST',
      body: JSON.stringify({ email, password }),
    });
  }

  async login(email: string, password: string) {
    const response = await this.request<{ access_token: string }>('/api/auth/login', {
      method: 'POST',
      body: JSON.stringify({ email, password }),
    });

    if (typeof window !== 'undefined' && response.access_token) {
      localStorage.setItem('token', response.access_token);
    }

    return response;
  }

  async logout() {
    if (typeof window !== 'undefined') {
      localStorage.removeItem('token');
    }

    await this.request('/api/auth/logout', { method: 'POST' });
  }

  async getCurrentUser() {
    return this.request('/api/auth/profile');
  }

  // Todo methods
  async getTodos(queryParams?: string) {
    const queryString = queryParams ? `?${queryParams}` : '';
    console.log('Fetching todos from:', `${this.baseUrl}/api/todos${queryString}`);

    const result = await this.request<Todo[]>(`/api/todos${queryString}`);
    console.log('Fetched todos result:', result);

    return result;
  }

  async getTodoById(id: string) {
    return this.request<Todo>(`/api/todos/${id}`);
  }

  async createTodo(title: string, description?: string) {
    return this.request<Todo>('/api/todos', {
      method: 'POST',
      body: JSON.stringify({
        title,
        description,
        status: 'pending',
        priority: 'medium'
      }),
    });
  }

  async updateTodo(id: string, title: string, description?: string, completed?: boolean) {
    return this.request<Todo>(`/api/todos/${id}`, {
      method: 'PUT',
      body: JSON.stringify({ title, description, completed }),
    });
  }

  async toggleTodo(id: string, completed: boolean) {
    return this.request<Todo>(`/api/todos/${id}/complete`, {
      method: 'PATCH',
      body: JSON.stringify({ completed }),
    });
  }

  async deleteTodo(id: string) {
    return this.request(`/api/todos/${id}`, {
      method: 'DELETE',
    });
  }
}

export const apiService = new ApiService();