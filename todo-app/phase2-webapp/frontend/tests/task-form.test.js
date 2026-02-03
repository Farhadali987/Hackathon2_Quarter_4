// tests for the TaskForm component
import React from 'react';
import { render, screen, fireEvent, waitFor } from '@testing-library/react';
import '@testing-library/jest-dom';
import { TaskForm } from '../components/tasks/task-form';

describe('TaskForm Component', () => {
  const mockOnCreateTask = jest.fn();

  beforeEach(() => {
    mockOnCreateTask.mockClear();
  });

  test('renders correctly', () => {
    render(<TaskForm onCreateTask={mockOnCreateTask} />);
    
    expect(screen.getByLabelText(/title \*/i)).toBeInTheDocument();
    expect(screen.getByLabelText(/description/i)).toBeInTheDocument();
    expect(screen.getByLabelText(/priority/i)).toBeInTheDocument();
    expect(screen.getByLabelText(/due date/i)).toBeInTheDocument();
    expect(screen.getByLabelText(/tags \(comma-separated\)/i)).toBeInTheDocument();
    expect(screen.getByRole('button', { name: /create task/i })).toBeInTheDocument();
  });

  test('displays error when submitting empty title', async () => {
    render(<TaskForm onCreateTask={mockOnCreateTask} />);
    
    fireEvent.click(screen.getByRole('button', { name: /create task/i }));
    
    await waitFor(() => {
      expect(screen.getByText(/title is required/i)).toBeInTheDocument();
    });
  });

  test('calls onCreateTask with correct data when form is submitted', async () => {
    render(<TaskForm onCreateTask={mockOnCreateTask} />);
    
    // Fill in the form
    fireEvent.change(screen.getByLabelText(/title \*/i), { target: { value: 'Test Task' } });
    fireEvent.change(screen.getByLabelText(/description/i), { target: { value: 'Test Description' } });
    fireEvent.change(screen.getByLabelText(/tags \(comma-separated\)/i), { target: { value: 'work, important' } });
    
    fireEvent.click(screen.getByRole('button', { name: /create task/i }));
    
    await waitFor(() => {
      expect(mockOnCreateTask).toHaveBeenCalledWith({
        title: 'Test Task',
        description: 'Test Description',
        priority: 'medium',
        dueDate: null,
        tags: ['work', 'important']
      });
    });
  });

  test('resets form after successful submission', async () => {
    const mockOnCreateTask = jest.fn().mockResolvedValue({});
    render(<TaskForm onCreateTask={mockOnCreateTask} />);
    
    // Fill in the form
    fireEvent.change(screen.getByLabelText(/title \*/i), { target: { value: 'Test Task' } });
    fireEvent.change(screen.getByLabelText(/description/i), { target: { value: 'Test Description' } });
    
    fireEvent.click(screen.getByRole('button', { name: /create task/i }));
    
    await waitFor(() => {
      expect(screen.getByLabelText(/title \*/i)).toHaveValue('');
      expect(screen.getByLabelText(/description/i)).toHaveValue('');
    });
  });
});