import React, { useState, useEffect } from 'react';
import Layout from '@/components/layout/Layout';
import Link from 'next/link';
import { useAuth } from '@/hooks/useAuth';
import { useTask } from '@/contexts/TaskContext';

const DashboardPage: React.FC = () => {
  const [stats, setStats] = useState({
    totalTasks: 0,
    completedTasks: 0,
    pendingTasks: 0
  });
  const [localLoading, setLocalLoading] = useState(true);
  const { user, loading: authLoading } = useAuth();
  const { state: taskState, fetchTodos } = useTask();

  useEffect(() => {
    // Calculate stats based on the shared task state
    const totalTasks = taskState.todos.length;
    const completedTasks = taskState.todos.filter(todo => todo.status === 'completed').length;
    const pendingTasks = taskState.todos.filter(todo => todo.status === 'pending').length;

    setStats({
      totalTasks,
      completedTasks,
      pendingTasks
    });

    // Set loading to false once we have the data
    if (!taskState.loading) {
      setLocalLoading(false);
    }
  }, [taskState.todos, taskState.loading]);

  if ((localLoading || authLoading) && taskState.todos.length === 0) {
    return (
      <Layout>
        <div className="flex justify-center items-center h-64">
          <div className="animate-spin rounded-full h-32 w-32 border-t-2 border-b-2 border-purple-500"></div>
        </div>
      </Layout>
    );
  }

  return (
    <Layout>
      <div className="relative overflow-hidden">
        {/* Subtle animated background */}
        <div className="absolute inset-0 gradient-animated opacity-5 -z-10"></div>

        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          <div className="px-4 py-8 sm:px-0">
            {/* Header Section */}
            <div className="mb-8 animate-fadeIn">
              <h1 className="text-4xl font-extrabold text-transparent bg-clip-text bg-gradient-to-r from-purple-600 via-pink-600 to-blue-600">
                Dashboard
              </h1>
              <p className="mt-2 text-gray-600">Welcome back! Here's an overview of your tasks.</p>
            </div>

            <div className="flex justify-between items-center mb-6">
              <h2 className="text-2xl font-bold text-gray-900">Task Statistics</h2>
              <button
                onClick={() => {
                  fetchTodos(); // This will be defined in the useEffect below
                }}
                disabled={taskState.loading}
                className="bg-indigo-600 hover:bg-indigo-700 text-white px-4 py-2 rounded-md text-sm font-medium disabled:opacity-50"
              >
                {taskState.loading ? 'Refreshing...' : 'Refresh Stats'}
              </button>
            </div>

            {/* Statistics Cards */}
            <div className="grid grid-cols-1 md:grid-cols-3 gap-6 mb-10">
              {/* Total Tasks Card */}
              <div className="bg-white overflow-hidden shadow-lg rounded-2xl card-hover animate-fadeIn border border-purple-100">
                <div className="px-6 py-6 sm:p-8">
                  <div className="flex items-center justify-between">
                    <div className="flex-1">
                      <dt className="text-sm font-medium text-gray-500 uppercase tracking-wide mb-2">Total Tasks</dt>
                      <dd className="flex items-baseline">
                        <div className="text-4xl font-extrabold text-transparent bg-clip-text bg-gradient-to-r from-purple-600 to-pink-600">{stats.totalTasks}</div>
                        <span className="ml-2 text-sm font-medium text-green-600">+0%</span>
                      </dd>
                    </div>
                    <div className="flex-shrink-0 gradient-primary rounded-2xl p-4 shadow-glow">
                      <svg className="h-10 w-10 text-white" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                        <path strokeLinecap="round" strokeLinejoin="round" strokeWidth="2" d="M9 5H7a2 2 0 00-2 2v12a2 2 0 002 2h10a2 2 0 002-2V7a2 2 0 00-2-2h-2M9 5a2 2 0 002 2h2a2 2 0 002-2M9 5a2 2 0 012-2h2a2 2 0 012 2" />
                      </svg>
                    </div>
                  </div>
                  <div className="mt-4">
                    <div className="w-full bg-gray-200 rounded-full h-2">
                      <div className="gradient-primary h-2 rounded-full" style={{width: '100%'}}></div>
                    </div>
                  </div>
                </div>
              </div>

              {/* Completed Tasks Card */}
              <div className="bg-white overflow-hidden shadow-lg rounded-2xl card-hover animate-fadeIn border border-green-100" style={{animationDelay: '0.1s'}}>
                <div className="px-6 py-6 sm:p-8">
                  <div className="flex items-center justify-between">
                    <div className="flex-1">
                      <dt className="text-sm font-medium text-gray-500 uppercase tracking-wide mb-2">Completed</dt>
                      <dd className="flex items-baseline">
                        <div className="text-4xl font-extrabold text-transparent bg-clip-text bg-gradient-to-r from-green-600 to-blue-600">{stats.completedTasks}</div>
                        <span className="ml-2 text-sm font-medium text-green-600">+0%</span>
                      </dd>
                    </div>
                    <div className="flex-shrink-0 gradient-success rounded-2xl p-4 shadow-glow">
                      <svg className="h-10 w-10 text-white" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                        <path strokeLinecap="round" strokeLinejoin="round" strokeWidth="2" d="M9 12l2 2 4-4m6 2a9 9 0 11-18 0 9 9 0 0118 0z" />
                      </svg>
                    </div>
                  </div>
                  <div className="mt-4">
                    <div className="w-full bg-gray-200 rounded-full h-2">
                      <div className="gradient-success h-2 rounded-full" style={{width: stats.totalTasks ? `${(stats.completedTasks / stats.totalTasks) * 100}%` : '0%'}}></div>
                    </div>
                  </div>
                </div>
              </div>

              {/* Pending Tasks Card */}
              <div className="bg-white overflow-hidden shadow-lg rounded-2xl card-hover animate-fadeIn border border-yellow-100" style={{animationDelay: '0.2s'}}>
                <div className="px-6 py-6 sm:p-8">
                  <div className="flex items-center justify-between">
                    <div className="flex-1">
                      <dt className="text-sm font-medium text-gray-500 uppercase tracking-wide mb-2">Pending</dt>
                      <dd className="flex items-baseline">
                        <div className="text-4xl font-extrabold text-transparent bg-clip-text bg-gradient-to-r from-yellow-600 to-orange-600">{stats.pendingTasks}</div>
                        <span className="ml-2 text-sm font-medium text-yellow-600">Active</span>
                      </dd>
                    </div>
                    <div className="flex-shrink-0 gradient-secondary rounded-2xl p-4 shadow-glow">
                      <svg className="h-10 w-10 text-white" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                        <path strokeLinecap="round" strokeLinejoin="round" strokeWidth="2" d="M12 8v4l3 3m6-3a9 9 0 11-18 0 9 9 0 0118 0z" />
                      </svg>
                    </div>
                  </div>
                  <div className="mt-4">
                    <div className="w-full bg-gray-200 rounded-full h-2">
                      <div className="gradient-secondary h-2 rounded-full" style={{width: stats.totalTasks ? `${(stats.pendingTasks / stats.totalTasks) * 100}%` : '0%'}}></div>
                    </div>
                  </div>
                </div>
              </div>
            </div>

            {/* Quick Actions Section */}
            <div className="mt-10 animate-fadeIn" style={{animationDelay: '0.3s'}}>
              <div className="flex items-center justify-between mb-6">
                <h2 className="text-2xl font-bold text-gray-900">Quick Actions</h2>
                <div className="flex items-center space-x-2">
                  <div className="w-2 h-2 bg-green-500 rounded-full animate-pulse"></div>
                  <span className="text-sm text-gray-500">All systems operational</span>
                </div>
              </div>

              <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
                {/* View All Tasks */}
                <Link href="/tasks" className="group bg-gradient-to-br from-purple-50 to-pink-50 p-8 rounded-2xl shadow-lg card-hover border-2 border-transparent hover:border-purple-300 transition-all duration-300">
                  <div className="flex items-center justify-between mb-4">
                    <div className="p-3 gradient-primary rounded-xl shadow-glow">
                      <svg className="h-8 w-8 text-white" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                        <path strokeLinecap="round" strokeLinejoin="round" strokeWidth="2" d="M9 5H7a2 2 0 00-2 2v12a2 2 0 002 2h10a2 2 0 002-2V7a2 2 0 00-2-2h-2M9 5a2 2 0 002 2h2a2 2 0 002-2M9 5a2 2 0 012-2h2a2 2 0 012 2m-6 9l2 2 4-4" />
                      </svg>
                    </div>
                    <svg className="h-6 w-6 text-purple-400 group-hover:translate-x-1 transition-transform" fill="currentColor" viewBox="0 0 20 20">
                      <path fillRule="evenodd" d="M10.293 3.293a1 1 0 011.414 0l6 6a1 1 0 010 1.414l-6 6a1 1 0 01-1.414-1.414L14.586 11H3a1 1 0 110-2h11.586l-4.293-4.293a1 1 0 010-1.414z" clipRule="evenodd" />
                    </svg>
                  </div>
                  <h3 className="text-xl font-bold text-gray-900 mb-2">View All Tasks</h3>
                  <p className="text-gray-600">Manage all your tasks in one organized place</p>
                </Link>

                {/* Create New Task */}
                <Link href="/tasks/create" className="group bg-gradient-to-br from-blue-50 to-cyan-50 p-8 rounded-2xl shadow-lg card-hover border-2 border-transparent hover:border-blue-300 transition-all duration-300">
                  <div className="flex items-center justify-between mb-4">
                    <div className="p-3 gradient-success rounded-xl shadow-glow">
                      <svg className="h-8 w-8 text-white" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                        <path strokeLinecap="round" strokeLinejoin="round" strokeWidth="2" d="M12 4v16m8-8H4" />
                      </svg>
                    </div>
                    <svg className="h-6 w-6 text-blue-400 group-hover:translate-x-1 transition-transform" fill="currentColor" viewBox="0 0 20 20">
                      <path fillRule="evenodd" d="M10.293 3.293a1 1 0 011.414 0l6 6a1 1 0 010 1.414l-6 6a1 1 0 01-1.414-1.414L14.586 11H3a1 1 0 110-2h11.586l-4.293-4.293a1 1 0 010-1.414z" clipRule="evenodd" />
                    </svg>
                  </div>
                  <h3 className="text-xl font-bold text-gray-900 mb-2">Create New Task</h3>
                  <p className="text-gray-600">Add a new task to your growing list</p>
                </Link>

                {/* Analytics */}
                <Link href="/analytics" className="group bg-gradient-to-br from-pink-50 to-rose-50 p-8 rounded-2xl shadow-lg card-hover border-2 border-transparent hover:border-pink-300 transition-all duration-300">
                  <div className="flex items-center justify-between mb-4">
                    <div className="p-3 gradient-secondary rounded-xl shadow-glow">
                      <svg className="h-8 w-8 text-white" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                        <path strokeLinecap="round" strokeLinejoin="round" strokeWidth="2" d="M9 19v-6a2 2 0 00-2-2H5a2 2 0 00-2 2v6a2 2 0 002 2h2a2 2 0 002-2zm0 0V9a2 2 0 012-2h2a2 2 0 012 2v10m-6 0a2 2 0 002 2h2a2 2 0 002-2m0 0V5a2 2 0 012-2h2a2 2 0 012 2v14a2 2 0 01-2 2h-2a2 2 0 01-2-2z" />
                      </svg>
                    </div>
                    <svg className="h-6 w-6 text-pink-400 group-hover:translate-x-1 transition-transform" fill="currentColor" viewBox="0 0 20 20">
                      <path fillRule="evenodd" d="M10.293 3.293a1 1 0 011.414 0l6 6a1 1 0 010 1.414l-6 6a1 1 0 01-1.414-1.414L14.586 11H3a1 1 0 110-2h11.586l-4.293-4.293a1 1 0 010-1.414z" clipRule="evenodd" />
                    </svg>
                  </div>
                  <h3 className="text-xl font-bold text-gray-900 mb-2">View Analytics</h3>
                  <p className="text-gray-600">Track your productivity and progress</p>
                </Link>
              </div>
            </div>

            {/* Recent Activity Section */}
            <div className="mt-12 animate-fadeIn" style={{animationDelay: '0.4s'}}>
              <h2 className="text-2xl font-bold text-gray-900 mb-6">Recent Activity</h2>
              <div className="bg-white rounded-2xl shadow-lg p-6 border border-gray-100">
                <div className="space-y-4">
                  {taskState.loading ? (
                    <div className="text-center py-4">
                      <div className="animate-spin rounded-full h-8 w-8 border-t-2 border-b-2 border-purple-500 mx-auto"></div>
                    </div>
                  ) : (
                    (taskState.todos || []).slice(0, 5).map((todo, index) => {
                      let activityAction = 'Created';
                      let activityColor = 'blue';

                      if (todo.status === 'completed') {
                        activityAction = 'Completed';
                        activityColor = 'green';
                      } else if (todo.status === 'pending') {
                        activityAction = 'Created';
                        activityColor = 'blue';
                      }

                      return (
                        <div key={todo.id} className="flex items-center space-x-4 p-4 rounded-xl hover:bg-gray-50 transition-colors">
                          <div className={`w-2 h-2 rounded-full ${activityColor === 'green' ? 'bg-green-500' : activityColor === 'blue' ? 'bg-blue-500' : 'bg-yellow-500'} animate-pulse`}></div>
                          <div className="flex-1">
                            <p className="text-sm font-medium text-gray-900">
                              <span className={`${activityColor === 'green' ? 'text-green-600' : activityColor === 'blue' ? 'text-blue-600' : 'text-yellow-600'}`}>
                                {activityAction}
                              </span> {todo.title}
                            </p>
                            <p className="text-xs text-gray-500">
                              {new Date(todo.createdAt).toLocaleDateString()}
                            </p>
                          </div>
                        </div>
                      );
                    })
                  )}
                  {(taskState.todos && taskState.todos.length === 0) && !taskState.loading && (
                    <div className="text-center py-4 text-gray-500">
                      No recent activity
                    </div>
                  )}
                </div>
              </div>
            </div>
          </div>
        </div>
      </div>
    </Layout>
  );
};

export default DashboardPage;