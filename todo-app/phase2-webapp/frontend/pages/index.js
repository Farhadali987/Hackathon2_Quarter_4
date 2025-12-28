// pages/index.js or pages/index.jsx
import { useState, useEffect } from 'react';
import Layout from '../components/Layout';
import { useAuth } from '../contexts/AuthContext';
import { todosAPI } from '../services/api';
import { format } from 'date-fns';

const Home = () => {
  const { user } = useAuth();
  const [todos, setTodos] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);

  useEffect(() => {
    if (user) {
      loadTodos();
    }
  }, [user]);

  const loadTodos = async () => {
    try {
      setLoading(true);
      const response = await todosAPI.getTodos({ status: 'pending' });
      setTodos(response.data.items || []);
    } catch (err) {
      setError(err.message);
    } finally {
      setLoading(false);
    }
  };

  if (!user) {
    return (
      <Layout title="Welcome">
        <div className="max-w-3xl mx-auto py-12 px-4 sm:px-6">
          <div className="text-center">
            <h1 className="text-3xl font-bold text-gray-900 sm:text-4xl">
              Welcome to Todo Application
            </h1>
            <p className="mt-4 text-lg text-gray-500">
              Please log in to access your todos
            </p>
          </div>
        </div>
      </Layout>
    );
  }

  if (loading) {
    return (
      <Layout title="Loading...">
        <div className="flex justify-center items-center h-64">
          <div className="animate-spin rounded-full h-12 w-12 border-t-2 border-b-2 border-primary-500"></div>
        </div>
      </Layout>
    );
  }

  if (error) {
    return (
      <Layout title="Error">
        <div className="bg-red-50 p-4 rounded-md">
          <div className="flex">
            <div className="ml-3">
              <h3 className="text-sm font-medium text-red-800">Error loading todos</h3>
              <div className="mt-2 text-sm text-red-700">
                <p>{error}</p>
              </div>
            </div>
          </div>
        </div>
      </Layout>
    );
  }

  return (
    <Layout title="Dashboard">
      <div className="px-4 py-6 sm:px-0">
        <div className="border-4 border-dashed border-gray-200 rounded-lg h-96 flex items-center justify-center">
          <div className="text-center">
            <h2 className="text-2xl font-bold text-gray-900">Todo Dashboard</h2>
            <p className="mt-2 text-gray-500">
              Welcome back, {user.name}! You have {todos.length} pending todos.
            </p>
          </div>
        </div>
      </div>

      {/* Todo List Preview */}
      {todos.length > 0 && (
        <div className="mt-8">
          <h3 className="text-lg font-medium text-gray-900 mb-4">Recent Todos</h3>
          <ul className="bg-white shadow overflow-hidden sm:rounded-md">
            {todos.slice(0, 5).map((todo) => (
              <li key={todo.id}>
                <div className="block hover:bg-gray-50">
                  <div className="flex items-center px-4 py-4 sm:px-6">
                    <div className="min-w-0 flex-1 flex items-center">
                      <div className="text-sm font-medium text-gray-900 truncate">
                        {todo.title}
                      </div>
                      {todo.due_date && (
                        <div className="ml-2 inline-flex items-center text-xs text-gray-500">
                          Due: {format(new Date(todo.due_date), 'MMM d, yyyy')}
                        </div>
                      )}
                    </div>
                    <div>
                      <span
                        className={`px-2 inline-flex text-xs leading-5 font-semibold rounded-full 
                          ${todo.priority === 'low' ? 'bg-green-100 text-green-800' :
                            todo.priority === 'medium' ? 'bg-blue-100 text-blue-800' :
                            todo.priority === 'high' ? 'bg-yellow-100 text-yellow-800' :
                            'bg-red-100 text-red-800'}`}
                      >
                        {todo.priority}
                      </span>
                    </div>
                  </div>
                </div>
              </li>
            ))}
          </ul>
        </div>
      )}
    </Layout>
  );
};

export default Home;