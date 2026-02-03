import React, { useState, useEffect } from 'react';
import Layout from '@/components/layout/Layout';
import { useRouter } from 'next/router';
import Link from 'next/link';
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

const TaskDetailPage: React.FC = () => {
  const router = useRouter();
  const { id } = router.query;
  const [todo, setTodo] = useState<Todo | null>(null);
  const [loading, setLoading] = useState(true);
  const [isEditing, setIsEditing] = useState(false);
  const [title, setTitle] = useState('');
  const [description, setDescription] = useState('');
  const [completed, setCompleted] = useState(false);

  useEffect(() => {
    if (id) {
      fetchTodo();
    }
  }, [id]);

  const fetchTodo = async () => {
    try {
      const data: Todo = await apiService.getTodoById(id as string);
      setTodo(data);
      setTitle(data.title);
      setDescription(data.description);
      setCompleted(data.status === 'completed');
    } catch (error) {
      console.error('Error fetching todo:', error);
      router.push('/tasks');
    } finally {
      setLoading(false);
    }
  };

  const toggleTodo = async () => {
    try {
      const updatedTodo: Todo = await apiService.toggleTodo(id as string, !completed);
      setTodo(updatedTodo);
      setCompleted(updatedTodo.status === 'completed');
    } catch (error) {
      console.error('Error toggling todo:', error);
    }
  };

  const updateTodo = async () => {
    try {
      const updatedTodo: Todo = await apiService.updateTodo(
        id as string,
        title,
        description,
        completed
      );
      setTodo(updatedTodo);
      setIsEditing(false);
    } catch (error) {
      console.error('Error updating todo:', error);
    }
  };

  const deleteTodo = async () => {
    if (!confirm('Are you sure you want to delete this todo?')) {
      return;
    }

    try {
      await apiService.deleteTodo(id as string);
      router.push('/tasks');
    } catch (error) {
      console.error('Error deleting todo:', error);
    }
  };

  if (loading) {
    return (
      <Layout>
        <div className="flex justify-center items-center h-64">
          <div className="animate-spin rounded-full h-32 w-32 border-t-2 border-b-2 border-indigo-500"></div>
        </div>
      </Layout>
    );
  }

  if (!todo) {
    return (
      <Layout>
        <div className="text-center py-12">
          <h3 className="mt-2 text-sm font-medium text-gray-900">Todo not found</h3>
          <p className="mt-1 text-sm text-gray-500">The requested todo could not be found.</p>
          <div className="mt-6">
            <Link
              href="/tasks"
              className="inline-flex items-center px-4 py-2 border border-transparent shadow-sm text-sm font-medium rounded-md text-white bg-indigo-600 hover:bg-indigo-700 focus:outline-none focus:ring-2 focus:ring-offset-2 focus:ring-indigo-500"
            >
              Back to Tasks
            </Link>
          </div>
        </div>
      </Layout>
    );
  }

  return (
    <Layout>
      <div className="max-w-3xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
        <div className="bg-white shadow overflow-hidden sm:rounded-lg">
          <div className="px-4 py-5 sm:px-6 border-b border-gray-200">
            <div className="flex justify-between items-center">
              <h3 className="text-lg leading-6 font-medium text-gray-900">
                {isEditing ? 'Edit Task' : 'Task Details'}
              </h3>
              <div className="flex space-x-2">
                {isEditing ? (
                  <>
                    <button
                      onClick={updateTodo}
                      className="bg-green-600 hover:bg-green-700 text-white px-4 py-2 rounded-md text-sm font-medium"
                    >
                      Save
                    </button>
                    <button
                      onClick={() => {
                        setIsEditing(false);
                        // Reset form to original values
                        setTitle(todo.title);
                        setDescription(todo.description);
                        setCompleted(todo.status === 'completed');
                      }}
                      className="bg-gray-600 hover:bg-gray-700 text-white px-4 py-2 rounded-md text-sm font-medium"
                    >
                      Cancel
                    </button>
                  </>
                ) : (
                  <button
                    onClick={() => setIsEditing(true)}
                    className="bg-indigo-600 hover:bg-indigo-700 text-white px-4 py-2 rounded-md text-sm font-medium"
                  >
                    Edit
                  </button>
                )}
                <button
                  onClick={deleteTodo}
                  className="bg-red-600 hover:bg-red-700 text-white px-4 py-2 rounded-md text-sm font-medium"
                >
                  Delete
                </button>
              </div>
            </div>
          </div>
          <div className="px-4 py-5 sm:p-6">
            {isEditing ? (
              <div className="space-y-4">
                <div>
                  <label htmlFor="title" className="block text-sm font-medium text-gray-700">
                    Title
                  </label>
                  <input
                    type="text"
                    id="title"
                    value={title}
                    onChange={(e) => setTitle(e.target.value)}
                    className="mt-1 block w-full border border-gray-300 rounded-md shadow-sm py-2 px-3 focus:outline-none focus:ring-indigo-500 focus:border-indigo-500 sm:text-sm"
                  />
                </div>
                <div>
                  <label htmlFor="description" className="block text-sm font-medium text-gray-700">
                    Description
                  </label>
                  <textarea
                    id="description"
                    rows={4}
                    value={description}
                    onChange={(e) => setDescription(e.target.value)}
                    className="mt-1 block w-full border border-gray-300 rounded-md shadow-sm py-2 px-3 focus:outline-none focus:ring-indigo-500 focus:border-indigo-500 sm:text-sm"
                  />
                </div>
                <div className="flex items-center">
                  <input
                    id="completed"
                    type="checkbox"
                    checked={completed}
                    onChange={(e) => setCompleted(e.target.checked)}
                    className="h-4 w-4 text-indigo-600 focus:ring-indigo-500 border-gray-300 rounded"
                  />
                  <label htmlFor="completed" className="ml-2 block text-sm text-gray-900">
                    Mark as completed
                  </label>
                </div>
              </div>
            ) : (
              <div>
                <div className="flex items-center mb-4">
                  <input
                    type="checkbox"
                    checked={todo.status === 'completed'}
                    onChange={toggleTodo}
                    className="h-5 w-5 text-indigo-600 focus:ring-indigo-500 border-gray-300 rounded"
                  />
                  <h1 className={`ml-3 text-2xl font-bold ${
                    todo.status === 'completed' ? 'line-through text-gray-500' : 'text-gray-900'
                  }`}>
                    {todo.title}
                  </h1>
                </div>
                
                {todo.description && (
                  <div className="mb-6">
                    <h2 className="text-sm font-medium text-gray-500 uppercase tracking-wide">Description</h2>
                    <p className="mt-2 text-gray-900 whitespace-pre-wrap">{todo.description}</p>
                  </div>
                )}
                
                <div className="grid grid-cols-2 gap-4">
                  <div>
                    <h2 className="text-sm font-medium text-gray-500 uppercase tracking-wide">Created</h2>
                    <p className="mt-1 text-gray-900">{new Date(todo.createdAt).toLocaleString()}</p>
                  </div>
                  <div>
                    <h2 className="text-sm font-medium text-gray-500 uppercase tracking-wide">Updated</h2>
                    <p className="mt-1 text-gray-900">{new Date(todo.updatedAt).toLocaleString()}</p>
                  </div>
                </div>
                
                <div className="mt-6">
                  <span className={`inline-flex items-center px-3 py-1 rounded-full text-sm font-medium ${
                    todo.status === 'completed'
                      ? 'bg-green-100 text-green-800'
                      : 'bg-yellow-100 text-yellow-800'
                  }`}>
                    {todo.status.charAt(0).toUpperCase() + todo.status.slice(1)}
                  </span>
                </div>
              </div>
            )}
          </div>
        </div>
        
        <div className="mt-6">
          <Link
            href="/tasks"
            className="inline-flex items-center px-4 py-2 border border-transparent text-sm font-medium rounded-md shadow-sm text-white bg-indigo-600 hover:bg-indigo-700 focus:outline-none focus:ring-2 focus:ring-offset-2 focus:ring-indigo-500"
          >
            Back to Tasks
          </Link>
        </div>
      </div>
    </Layout>
  );
};

export default TaskDetailPage;