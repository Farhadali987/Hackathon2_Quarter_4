'use client';

import React, { createContext, useContext, useReducer, ReactNode } from 'react';
import { apiService } from '@/services/apiService';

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

interface TaskState {
  todos: Todo[];
  loading: boolean;
}

type TaskAction =
  | { type: 'SET_LOADING'; payload: boolean }
  | { type: 'SET_TODOS'; payload: Todo[] }
  | { type: 'ADD_TODO'; payload: Todo }
  | { type: 'UPDATE_TODO'; payload: Todo }
  | { type: 'DELETE_TODO'; payload: string };

const initialState: TaskState = {
  todos: [],
  loading: false,
};

const TaskReducer = (state: TaskState, action: TaskAction): TaskState => {
  switch (action.type) {
    case 'SET_LOADING':
      return { ...state, loading: action.payload };
    case 'SET_TODOS':
      return { ...state, todos: action.payload };
    case 'ADD_TODO':
      return { ...state, todos: [...state.todos, action.payload] };
    case 'UPDATE_TODO':
      return {
        ...state,
        todos: state.todos.map(todo =>
          todo.id === action.payload.id ? action.payload : todo
        ),
      };
    case 'DELETE_TODO':
      return {
        ...state,
        todos: state.todos.filter(todo => todo.id !== action.payload),
      };
    default:
      return state;
  }
};

interface TaskContextType {
  state: TaskState;
  fetchTodos: () => Promise<void>;
  addTodo: (title: string, description?: string) => Promise<void>;
  updateTodo: (id: string, updates: Partial<Todo>) => Promise<void>;
  toggleTodo: (id: string) => Promise<void>;
  deleteTodo: (id: string) => Promise<void>;
}

const TaskContext = createContext<TaskContextType | undefined>(undefined);

export const TaskProvider: React.FC<{ children: ReactNode }> = ({ children }) => {
  const [state, dispatch] = useReducer(TaskReducer, initialState);

  const fetchTodos = async () => {
    dispatch({ type: 'SET_LOADING', payload: true });
    try {
      const todosData = await apiService.getTodos();
      const todosArray = Array.isArray(todosData) ? todosData : [];
      dispatch({ type: 'SET_TODOS', payload: todosArray });
    } catch (error) {
      console.error('Error fetching todos:', error);
      dispatch({ type: 'SET_TODOS', payload: [] });
    } finally {
      dispatch({ type: 'SET_LOADING', payload: false });
    }
  };

  const addTodo = async (title: string, description?: string) => {
    try {
      const newTodo = await apiService.createTodo(title, description);
      dispatch({ type: 'ADD_TODO', payload: newTodo });
      return newTodo;
    } catch (error) {
      console.error('Error adding todo:', error);
      throw error;
    }
  };

  const updateTodo = async (id: string, updates: Partial<Todo>) => {
    try {
      const updatedTodo = await apiService.updateTodo(
        id,
        updates.title || '',
        updates.description,
        updates.status === 'completed'
      );
      dispatch({ type: 'UPDATE_TODO', payload: updatedTodo });
      return updatedTodo;
    } catch (error) {
      console.error('Error updating todo:', error);
      throw error;
    }
  };

  const toggleTodo = async (id: string) => {
    try {
      // Find the current todo to determine its status
      const currentTodo = state.todos.find(todo => todo.id === id);
      if (!currentTodo) return;

      // Determine the new completed status
      const newCompletedStatus = currentTodo.status !== 'completed';
      const updatedTodo = await apiService.toggleTodo(id, newCompletedStatus);
      dispatch({ type: 'UPDATE_TODO', payload: updatedTodo });
      return updatedTodo;
    } catch (error) {
      console.error('Error toggling todo:', error);
      throw error;
    }
  };

  const deleteTodo = async (id: string) => {
    try {
      await apiService.deleteTodo(id);
      dispatch({ type: 'DELETE_TODO', payload: id });
    } catch (error) {
      console.error('Error deleting todo:', error);
      throw error;
    }
  };

  return (
    <TaskContext.Provider
      value={{
        state,
        fetchTodos,
        addTodo,
        updateTodo,
        toggleTodo,
        deleteTodo,
      }}
    >
      {children}
    </TaskContext.Provider>
  );
};

export const useTask = () => {
  const context = useContext(TaskContext);
  if (!context) {
    throw new Error('useTask must be used within a TaskProvider');
  }
  return context;
};