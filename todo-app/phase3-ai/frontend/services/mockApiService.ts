// Mock API service for handling requests when backend is not available
class MockApiService {
  private todos: any[] = [];
  private currentUser: any = null;
  private isLoggedIn: boolean = false;

  constructor() {
    // Initialize with some mock data
    this.todos = [
      {
        id: '1',
        title: 'Sample Task 1',
        description: 'This is a sample task to demonstrate the UI',
        status: 'pending',
        priority: 'medium',
        dueDate: new Date(Date.now() + 7 * 24 * 60 * 60 * 1000).toISOString(), // 7 days from now
        completedAt: null,
        createdAt: new Date().toISOString(),
        updatedAt: new Date().toISOString(),
        userId: 'mock-user-1'
      },
      {
        id: '2',
        title: 'Sample Task 2',
        description: 'Another sample task for testing',
        status: 'completed',
        priority: 'high',
        dueDate: new Date(Date.now() - 2 * 24 * 60 * 60 * 1000).toISOString(), // 2 days ago
        completedAt: new Date().toISOString(),
        createdAt: new Date().toISOString(),
        updatedAt: new Date().toISOString(),
        userId: 'mock-user-1'
      }
    ];

    // Simulate a logged-in user
    this.currentUser = {
      id: 'mock-user-1',
      email: 'user@example.com',
      name: 'Test User',
      createdAt: new Date().toISOString()
    };
    this.isLoggedIn = true;
  }

  // Generic method to simulate API requests
  async request<T>(
    endpoint: string,
    options: RequestInit = {}
  ): Promise<T> {
    // Simulate network delay
    await new Promise(resolve => setTimeout(resolve, 300));

    // Handle different endpoints
    if (endpoint === '/api/auth/login') {
      const body = options.body ? JSON.parse(options.body.toString()) : {};
      const { email } = body;
      return {
        access_token: 'mock-jwt-token',
        token_type: 'bearer'
      } as T;
    }

    if (endpoint === '/api/auth/register') {
      return {
        id: 'mock-user-2',
        email: 'newuser@example.com',
        name: 'New User',
        createdAt: new Date().toISOString()
      } as T;
    }

    if (endpoint === '/api/auth/me' || endpoint === '/api/auth/profile') {
      return this.currentUser as T;
    }

    if (endpoint === '/api/todos') {
      return this.todos as T;
    }

    if (endpoint.startsWith('/api/todos/') && endpoint.endsWith('/toggle')) {
      const id = endpoint.split('/')[2]; // Extract ID from /api/todos/{id}/toggle
      const todoIndex = this.todos.findIndex(todo => todo.id === id);
      
      if (todoIndex !== -1) {
        const newStatus = this.todos[todoIndex].status === 'completed' ? 'pending' : 'completed';
        this.todos[todoIndex].status = newStatus;
        this.todos[todoIndex].updatedAt = new Date().toISOString();
        
        if (newStatus === 'completed') {
          this.todos[todoIndex].completedAt = new Date().toISOString();
        } else {
          this.todos[todoIndex].completedAt = null;
        }
        
        return this.todos[todoIndex] as T;
      }
      
      throw new Error('Todo not found');
    }

    if (endpoint.startsWith('/api/todos/')) {
      const id = endpoint.split('/')[2]; // Extract ID from /api/todos/{id}
      
      if (options.method === 'DELETE') {
        this.todos = this.todos.filter(todo => todo.id !== id);
        return {} as T;
      }
      
      if (options.method === 'PUT') {
        const updateData = options.body ? JSON.parse(options.body.toString()) : {};
        const todoIndex = this.todos.findIndex(todo => todo.id === id);

        if (todoIndex !== -1) {
          this.todos[todoIndex] = { ...this.todos[todoIndex], ...updateData, updatedAt: new Date().toISOString() };
          return this.todos[todoIndex] as T;
        }

        throw new Error('Todo not found');
      }
      
      // GET request for specific todo
      const todo = this.todos.find(todo => todo.id === id);
      if (todo) {
        return todo as T;
      }
      throw new Error('Todo not found');
    }

    if (endpoint === '/api/todos/create') {
      const body = options.body ? JSON.parse(options.body.toString()) : {};
      const { title, description } = body;
      const newTodo = {
        id: (this.todos.length + 1).toString(),
        title,
        description: description || '',
        status: 'pending',
        priority: 'medium',
        dueDate: null,
        completedAt: null,
        createdAt: new Date().toISOString(),
        updatedAt: new Date().toISOString(),
        userId: this.currentUser.id
      };

      this.todos.push(newTodo);
      return newTodo as T;
    }

    // Default response
    return {} as T;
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
    this.isLoggedIn = false;
  }

  async getCurrentUser() {
    return this.request('/api/auth/me');
  }

  // Todo methods
  async getTodos(queryParams?: string) {
    return this.request('/api/todos');
  }

  async getTodoById(id: string) {
    return this.request(`/api/todos/${id}`);
  }

  async createTodo(title: string, description?: string) {
    return this.request('/api/todos/create', {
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
    return this.request(`/api/todos/${id}`, {
      method: 'PUT',
      body: JSON.stringify({ title, description, completed }),
    });
  }

  async toggleTodo(id: string, completed: boolean) {
    return this.request(`/api/todos/${id}/toggle`, {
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

export const mockApiService = new MockApiService();