'use client';

import { useTask } from '@/contexts/TaskContext';
import { useEffect, useState } from 'react';
import { FiPlus, FiEdit2, FiTrash2, FiCheck, FiX } from 'react-icons/fi';
import Link from 'next/link';

export default function TasksPage() {
  const { state, fetchTodos, toggleTodo, deleteTodo, updateTodo } = useTask();
  const [editingId, setEditingId] = useState<string | null>(null);
  const [editTitle, setEditTitle] = useState('');
  const [editDescription, setEditDescription] = useState('');

  useEffect(() => {
    fetchTodos();
  }, [fetchTodos]);

  const startEditing = (todo: any) => {
    setEditingId(todo.id);
    setEditTitle(todo.title);
    setEditDescription(todo.description || '');
  };

  const saveEdit = async (id: string) => {
    try {
      await updateTodo(id, { title: editTitle, description: editDescription });
      setEditingId(null);
    } catch (error) {
      console.error('Error updating task:', error);
    }
  };

  const cancelEdit = () => {
    setEditingId(null);
    setEditTitle('');
    setEditDescription('');
  };

  return (
    <div className="max-w-4xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
      <div className="mb-8">
        <h1 className="text-3xl font-bold text-transparent bg-clip-text bg-gradient-to-r from-purple-600 to-pink-600">
          My Tasks
        </h1>
        <p className="text-gray-600 mt-2">
          Manage your tasks efficiently and stay organized
        </p>
      </div>

      <div className="bg-white rounded-xl shadow-lg p-6 border border-gray-200 card-hover">
        <div className="flex flex-col sm:flex-row justify-between items-start sm:items-center gap-4 mb-6">
          <h2 className="text-xl font-semibold text-gray-900">All Tasks</h2>
          <Link
            href="/chat"
            className="bg-gradient-to-r from-purple-600 to-pink-600 hover:from-purple-700 hover:to-pink-700 text-white font-medium py-2 px-4 rounded-lg shadow-md transition-all duration-300 transform hover:scale-105"
          >
            Add New Task
          </Link>
        </div>

        {state.loading ? (
          <div className="text-center py-12">
            <div className="inline-block animate-spin rounded-full h-10 w-10 border-t-2 border-b-2 border-purple-500"></div>
            <p className="mt-4 text-gray-600">Loading tasks...</p>
          </div>
        ) : state.todos.length === 0 ? (
          <div className="text-center py-12">
            <div className="mx-auto bg-gradient-to-r from-purple-100 to-pink-100 w-16 h-16 rounded-full flex items-center justify-center mb-4">
              <FiPlus className="h-8 w-8 text-purple-600" />
            </div>
            <h3 className="text-lg font-medium text-gray-900 mb-1">No tasks yet</h3>
            <p className="text-gray-500 mb-4">Get started by adding a new task</p>
            <Link
              href="/chat"
              className="inline-block bg-gradient-to-r from-purple-600 to-pink-600 hover:from-purple-700 hover:to-pink-700 text-white font-medium py-2 px-4 rounded-lg shadow-md transition-all duration-300 transform hover:scale-105"
            >
              Add your first task
            </Link>
          </div>
        ) : (
          <div className="space-y-4">
            {state.todos.map((todo) => (
              <div
                key={todo.id}
                className={`p-4 rounded-lg border transition-all duration-300 hover:shadow-md ${
                  todo.status === 'completed'
                    ? 'bg-green-50 border-green-200'
                    : 'bg-white border-gray-200'
                }`}
              >
                {editingId === todo.id ? (
                  <div className="space-y-3">
                    <input
                      type="text"
                      value={editTitle}
                      onChange={(e) => setEditTitle(e.target.value)}
                      className="w-full p-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-purple-500 focus:border-transparent"
                      placeholder="Task title"
                    />
                    <textarea
                      value={editDescription}
                      onChange={(e) => setEditDescription(e.target.value)}
                      className="w-full p-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-purple-500 focus:border-transparent"
                      placeholder="Task description"
                      rows={2}
                    />
                    <div className="flex space-x-2">
                      <button
                        onClick={() => saveEdit(todo.id)}
                        className="flex items-center bg-green-500 hover:bg-green-600 text-white px-3 py-1 rounded-lg text-sm"
                      >
                        <FiCheck className="mr-1" /> Save
                      </button>
                      <button
                        onClick={cancelEdit}
                        className="flex items-center bg-gray-500 hover:bg-gray-600 text-white px-3 py-1 rounded-lg text-sm"
                      >
                        <FiX className="mr-1" /> Cancel
                      </button>
                    </div>
                  </div>
                ) : (
                  <div className="flex items-start justify-between">
                    <div className="flex items-start space-x-3">
                      <button
                        onClick={() => toggleTodo(todo.id)}
                        className={`mt-1 flex-shrink-0 w-5 h-5 rounded-full border flex items-center justify-center ${
                          todo.status === 'completed'
                            ? 'bg-green-500 border-green-500'
                            : 'border-gray-300'
                        }`}
                      >
                        {todo.status === 'completed' && (
                          <FiCheck className="text-white text-xs" />
                        )}
                      </button>
                      <div>
                        <h3
                          className={`font-medium ${
                            todo.status === 'completed'
                              ? 'text-gray-500 line-through'
                              : 'text-gray-900'
                          }`}
                        >
                          {todo.title}
                        </h3>
                        {todo.description && (
                          <p
                            className={`text-sm mt-1 ${
                              todo.status === 'completed'
                                ? 'text-gray-400 line-through'
                                : 'text-gray-600'
                            }`}
                          >
                            {todo.description}
                          </p>
                        )}
                        {todo.dueDate && (
                          <p className="text-xs text-gray-500 mt-1">
                            Due: {new Date(todo.dueDate).toLocaleDateString()}
                          </p>
                        )}
                        <div className="flex items-center mt-2 space-x-2">
                          <span
                            className={`px-2 py-1 rounded-full text-xs font-medium ${
                              todo.priority === 'high'
                                ? 'bg-red-100 text-red-800'
                                : todo.priority === 'medium'
                                ? 'bg-yellow-100 text-yellow-800'
                                : 'bg-green-100 text-green-800'
                            }`}
                          >
                            {todo.priority} priority
                          </span>
                          <span
                            className={`px-2 py-1 rounded-full text-xs font-medium ${
                              todo.status === 'completed'
                                ? 'bg-green-100 text-green-800'
                                : 'bg-yellow-100 text-yellow-800'
                            }`}
                          >
                            {todo.status}
                          </span>
                        </div>
                      </div>
                    </div>
                    <div className="flex space-x-2">
                      <button
                        onClick={() => startEditing(todo)}
                        className="p-2 text-gray-500 hover:text-purple-600 hover:bg-purple-50 rounded-lg"
                      >
                        <FiEdit2 size={16} />
                      </button>
                      <button
                        onClick={() => deleteTodo(todo.id)}
                        className="p-2 text-gray-500 hover:text-red-600 hover:bg-red-50 rounded-lg"
                      >
                        <FiTrash2 size={16} />
                      </button>
                    </div>
                  </div>
                )}
              </div>
            ))}
          </div>
        )}
      </div>
    </div>
  );
}