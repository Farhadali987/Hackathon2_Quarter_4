'use client';

import { useTask } from '@/contexts/TaskContext';
import { useEffect } from 'react';
import Link from 'next/link';

export default function DashboardPage() {
  const { state, fetchTodos } = useTask();

  useEffect(() => {
    fetchTodos();
  }, [fetchTodos]);

  return (
    <div className="max-w-4xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
      <div className="mb-8">
        <h1 className="text-3xl font-bold text-transparent bg-clip-text bg-gradient-to-r from-purple-600 to-pink-600">
          Dashboard
        </h1>
        <p className="text-gray-600 mt-2">
          Overview of your tasks and productivity metrics
        </p>
      </div>

      <div className="grid grid-cols-1 md:grid-cols-3 gap-6 mb-8">
        <div className="bg-white rounded-xl shadow-lg p-6 border border-gray-200 card-hover">
          <h3 className="text-lg font-semibold text-gray-900 mb-2">Total Tasks</h3>
          <p className="text-3xl font-bold text-purple-600">{state.todos.length}</p>
        </div>
        <div className="bg-white rounded-xl shadow-lg p-6 border border-gray-200 card-hover">
          <h3 className="text-lg font-semibold text-gray-900 mb-2">Completed</h3>
          <p className="text-3xl font-bold text-green-600">
            {state.todos.filter(todo => todo.status === 'completed').length}
          </p>
        </div>
        <div className="bg-white rounded-xl shadow-lg p-6 border border-gray-200 card-hover">
          <h3 className="text-lg font-semibold text-gray-900 mb-2">Pending</h3>
          <p className="text-3xl font-bold text-yellow-600">
            {state.todos.filter(todo => todo.status === 'pending').length}
          </p>
        </div>
      </div>

      <div className="bg-white rounded-xl shadow-lg p-6 border border-gray-200 mb-8 card-hover">
        <div className="flex flex-col sm:flex-row justify-between items-start sm:items-center gap-4 mb-4">
          <h2 className="text-xl font-semibold text-gray-900">Recent Tasks</h2>
          <Link
            href="/chat"
            className="bg-gradient-to-r from-purple-600 to-pink-600 hover:from-purple-700 hover:to-pink-700 text-white font-medium py-2 px-4 rounded-lg shadow-md transition-all duration-300 transform hover:scale-105"
          >
            Manage with AI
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
              <svg xmlns="http://www.w3.org/2000/svg" className="h-8 w-8 text-purple-600" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M9 5H7a2 2 0 00-2 2v12a2 2 0 002 2h10a2 2 0 002-2V7a2 2 0 00-2-2h-2M9 5a2 2 0 002 2h2a2 2 0 002-2M9 5a2 2 0 012-2h2a2 2 0 012 2" />
              </svg>
            </div>
            <p className="text-gray-600 mb-4">No tasks found. Start by adding some tasks!</p>
            <Link
              href="/chat"
              className="inline-block bg-gradient-to-r from-purple-600 to-pink-600 hover:from-purple-700 hover:to-pink-700 text-white font-medium py-2 px-4 rounded-lg shadow-md transition-all duration-300 transform hover:scale-105"
            >
              Add your first task
            </Link>
          </div>
        ) : (
          <div className="space-y-4">
            {state.todos.slice(0, 5).map((todo) => (
              <div
                key={todo.id}
                className={`p-4 rounded-lg border transition-all duration-300 hover:shadow-md ${
                  todo.status === 'completed'
                    ? 'bg-green-50 border-green-200'
                    : 'bg-white border-gray-200'
                }`}
              >
                <div className="flex justify-between items-start">
                  <div>
                    <h3 className="font-medium text-gray-900">{todo.title}</h3>
                    {todo.description && (
                      <p className="text-gray-600 text-sm mt-1">{todo.description}</p>
                    )}
                    {todo.dueDate && (
                      <p className="text-gray-500 text-xs mt-2">
                        Due: {new Date(todo.dueDate).toLocaleDateString()}
                      </p>
                    )}
                  </div>
                  <span className={`px-2 py-1 rounded-full text-xs font-medium ${
                    todo.status === 'completed'
                      ? 'bg-green-100 text-green-800'
                      : 'bg-yellow-100 text-yellow-800'
                  }`}>
                    {todo.status}
                  </span>
                </div>
              </div>
            ))}
          </div>
        )}
      </div>
    </div>
  );
}