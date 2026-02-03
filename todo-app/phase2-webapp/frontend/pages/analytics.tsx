import React, { useState, useEffect } from 'react';
import Layout from '@/components/layout/Layout';
import { useAuth } from '@/hooks/useAuth';
import { useTask } from '@/contexts/TaskContext';

interface WeeklyProgressData {
  date: string;
  completed: number;
}

const AnalyticsPage: React.FC = () => {
  const [stats, setStats] = useState({
    totalTasks: 0,
    completedTasks: 0,
    pendingTasks: 0,
    overdueTasks: 0,
    averageCompletionTime: 0,
    weeklyProgress: [] as WeeklyProgressData[]
  });
  const [localLoading, setLocalLoading] = useState(true);
  const { user, loading: authLoading } = useAuth();
  const { state: taskState, fetchTodos } = useTask();

  useEffect(() => {
    // Calculate stats based on the shared task state
    const todosArray = taskState.todos;

    const totalTasks = todosArray.length;
    const completedTasks = todosArray.filter(todo => todo.status === 'completed').length;
    const pendingTasks = todosArray.filter(todo => todo.status === 'pending').length;

    // Calculate overdue tasks (assuming todos have a dueDate property)
    const today = new Date();
    const overdueTasks = todosArray.filter(todo =>
      todo.dueDate && new Date(todo.dueDate) < today && todo.status !== 'completed'
    ).length;

    // Calculate average completion time (simplified calculation)
    let totalCompletionTime = 0;
    let completedCount = 0;
    todosArray.forEach(todo => {
      if (todo.status === 'completed' && todo.createdAt && todo.completedAt) {
        const created = new Date(todo.createdAt);
        const completed = new Date(todo.completedAt);
        totalCompletionTime += (completed.getTime() - created.getTime()) / (1000 * 60 * 60 * 24); // days
        completedCount++;
      }
    });
    const averageCompletionTime = completedCount > 0 ? totalCompletionTime / completedCount : 0;

    // Calculate weekly progress (last 7 days)
    const weeklyProgress = [];
    for (let i = 6; i >= 0; i--) {
      const date = new Date();
      date.setDate(date.getDate() - i);
      const dateString = date.toISOString().split('T')[0];

      const dayCompleted = todosArray.filter(todo =>
        todo.status === 'completed' &&
        todo.completedAt &&
        new Date(todo.completedAt).toISOString().split('T')[0] === dateString
      ).length;

      weeklyProgress.push({
        date: dateString,
        completed: dayCompleted
      });
    }

    setStats({
      totalTasks,
      completedTasks,
      pendingTasks,
      overdueTasks,
      averageCompletionTime: parseFloat(averageCompletionTime.toFixed(1)),
      weeklyProgress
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
                Analytics Dashboard
              </h1>
              <p className="mt-2 text-gray-600">Track your productivity and task completion trends.</p>
            </div>

            <div className="flex justify-between items-center mb-6">
              <h2 className="text-2xl font-bold text-gray-900">Performance Metrics</h2>
              <button
                onClick={() => fetchTodos()}
                disabled={taskState.loading}
                className="bg-indigo-600 hover:bg-indigo-700 text-white px-4 py-2 rounded-md text-sm font-medium disabled:opacity-50"
              >
                {taskState.loading ? 'Refreshing...' : 'Refresh Data'}
              </button>
            </div>

            {/* Statistics Cards */}
            <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6 mb-10">
              {/* Total Tasks Card */}
              <div className="bg-white overflow-hidden shadow-lg rounded-2xl card-hover animate-fadeIn border border-purple-100">
                <div className="px-6 py-6 sm:p-8">
                  <div className="flex items-center justify-between">
                    <div className="flex-1">
                      <dt className="text-sm font-medium text-gray-500 uppercase tracking-wide mb-2">Total Tasks</dt>
                      <dd className="flex items-baseline">
                        <div className="text-4xl font-extrabold text-transparent bg-clip-text bg-gradient-to-r from-purple-600 to-pink-600">{stats.totalTasks}</div>
                      </dd>
                    </div>
                    <div className="flex-shrink-0 gradient-primary rounded-2xl p-4 shadow-glow">
                      <svg className="h-10 w-10 text-white" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                        <path strokeLinecap="round" strokeLinejoin="round" strokeWidth="2" d="M9 5H7a2 2 0 00-2 2v12a2 2 0 002 2h10a2 2 0 002-2V7a2 2 0 00-2-2h-2M9 5a2 2 0 002 2h2a2 2 0 002-2M9 5a2 2 0 012-2h2a2 2 0 012 2" />
                      </svg>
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
                        <span className="ml-2 text-sm font-medium text-green-600">
                          {stats.totalTasks ? `(${Math.round((stats.completedTasks / stats.totalTasks) * 100)}%)` : '(0%)'}
                        </span>
                      </dd>
                    </div>
                    <div className="flex-shrink-0 gradient-success rounded-2xl p-4 shadow-glow">
                      <svg className="h-10 w-10 text-white" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                        <path strokeLinecap="round" strokeLinejoin="round" strokeWidth="2" d="M9 12l2 2 4-4m6 2a9 9 0 11-18 0 9 9 0 0118 0z" />
                      </svg>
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
                        <span className="ml-2 text-sm font-medium text-yellow-600">
                          {stats.totalTasks ? `(${Math.round((stats.pendingTasks / stats.totalTasks) * 100)}%)` : '(0%)'}
                        </span>
                      </dd>
                    </div>
                    <div className="flex-shrink-0 gradient-secondary rounded-2xl p-4 shadow-glow">
                      <svg className="h-10 w-10 text-white" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                        <path strokeLinecap="round" strokeLinejoin="round" strokeWidth="2" d="M12 8v4l3 3m6-3a9 9 0 11-18 0 9 9 0 0118 0z" />
                      </svg>
                    </div>
                  </div>
                </div>
              </div>

              {/* Overdue Tasks Card */}
              <div className="bg-white overflow-hidden shadow-lg rounded-2xl card-hover animate-fadeIn border border-red-100" style={{animationDelay: '0.3s'}}>
                <div className="px-6 py-6 sm:p-8">
                  <div className="flex items-center justify-between">
                    <div className="flex-1">
                      <dt className="text-sm font-medium text-gray-500 uppercase tracking-wide mb-2">Overdue</dt>
                      <dd className="flex items-baseline">
                        <div className="text-4xl font-extrabold text-transparent bg-clip-text bg-gradient-to-r from-red-600 to-orange-600">{stats.overdueTasks}</div>
                        <span className="ml-2 text-sm font-medium text-red-600">
                          {stats.totalTasks ? `(${Math.round((stats.overdueTasks / stats.totalTasks) * 100)}%)` : '(0%)'}
                        </span>
                      </dd>
                    </div>
                    <div className="flex-shrink-0 gradient-danger rounded-2xl p-4 shadow-glow">
                      <svg className="h-10 w-10 text-white" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                        <path strokeLinecap="round" strokeLinejoin="round" strokeWidth="2" d="M12 9v2m0 4h.01m-6.938 4h13.856c1.54 0 2.502-1.667 1.732-3L13.732 4c-.77-1.333-2.694-1.333-3.464 0L3.34 16c-.77 1.333.192 3 1.732 3z" />
                      </svg>
                    </div>
                  </div>
                </div>
              </div>
            </div>

            {/* Additional Metrics */}
            <div className="grid grid-cols-1 md:grid-cols-2 gap-6 mb-10">
              {/* Average Completion Time */}
              <div className="bg-white overflow-hidden shadow-lg rounded-2xl card-hover animate-fadeIn border border-blue-100">
                <div className="px-6 py-6 sm:p-8">
                  <div className="flex items-center justify-between">
                    <div className="flex-1">
                      <dt className="text-sm font-medium text-gray-500 uppercase tracking-wide mb-2">Avg. Completion Time</dt>
                      <dd className="flex items-baseline">
                        <div className="text-4xl font-extrabold text-transparent bg-clip-text bg-gradient-to-r from-blue-600 to-cyan-600">
                          {stats.averageCompletionTime} days
                        </div>
                      </dd>
                    </div>
                    <div className="flex-shrink-0 gradient-info rounded-2xl p-4 shadow-glow">
                      <svg className="h-10 w-10 text-white" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                        <path strokeLinecap="round" strokeLinejoin="round" strokeWidth="2" d="M12 8v4l3 3m6-3a9 9 0 11-18 0 9 9 0 0118 0z" />
                      </svg>
                    </div>
                  </div>
                </div>
              </div>

              {/* Productivity Score */}
              <div className="bg-white overflow-hidden shadow-lg rounded-2xl card-hover animate-fadeIn border border-indigo-100">
                <div className="px-6 py-6 sm:p-8">
                  <div className="flex items-center justify-between">
                    <div className="flex-1">
                      <dt className="text-sm font-medium text-gray-500 uppercase tracking-wide mb-2">Productivity Score</dt>
                      <dd className="flex items-baseline">
                        <div className="text-4xl font-extrabold text-transparent bg-clip-text bg-gradient-to-r from-indigo-600 to-purple-600">
                          {stats.completedTasks > 0 && stats.totalTasks > 0 
                            ? Math.round((stats.completedTasks / stats.totalTasks) * 100) 
                            : 0}%
                        </div>
                      </dd>
                    </div>
                    <div className="flex-shrink-0 gradient-warning rounded-2xl p-4 shadow-glow">
                      <svg className="h-10 w-10 text-white" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                        <path strokeLinecap="round" strokeLinejoin="round" strokeWidth="2" d="M9 19v-6a2 2 0 00-2-2H5a2 2 0 00-2 2v6a2 2 0 002 2h2a2 2 0 002-2zm0 0V9a2 2 0 012-2h2a2 2 0 012 2v10m-6 0a2 2 0 002 2h2a2 2 0 002-2m0 0V5a2 2 0 012-2h2a2 2 0 012 2v14a2 2 0 01-2 2h-2a2 2 0 01-2-2z" />
                      </svg>
                    </div>
                  </div>
                </div>
              </div>
            </div>

            {/* Weekly Progress Chart */}
            <div className="bg-white rounded-2xl shadow-lg p-6 border border-gray-100 mb-10">
              <h3 className="text-xl font-bold text-gray-900 mb-6">Weekly Progress</h3>
              <div className="overflow-x-auto">
                <div className="flex items-end space-x-2 h-64 min-w-max">
                  {stats.weeklyProgress.map((day, index) => {
                    // Calculate height percentage based on max value
                    const maxValue = Math.max(...stats.weeklyProgress.map(d => d.completed), 1);
                    const heightPercentage = (day.completed / maxValue) * 100;
                    
                    return (
                      <div key={index} className="flex flex-col items-center flex-1">
                        <div className="text-xs text-gray-500 mb-2">
                          {new Date(day.date).toLocaleDateString('en-US', { weekday: 'short' })}
                        </div>
                        <div 
                          className="w-3/4 bg-gradient-to-t from-purple-500 to-pink-500 rounded-t-lg transition-all duration-500 ease-out"
                          style={{ 
                            height: `${heightPercentage}%`,
                            minHeight: day.completed === 0 ? '8px' : '0'
                          }}
                        ></div>
                        <div className="text-xs mt-2 text-gray-700">{day.completed}</div>
                        <div className="text-xs text-gray-500">
                          {new Date(day.date).toLocaleDateString('en-US', { month: 'short', day: 'numeric' })}
                        </div>
                      </div>
                    );
                  })}
                </div>
              </div>
            </div>

            {/* Productivity Tips */}
            <div className="bg-gradient-to-br from-blue-50 to-indigo-50 rounded-2xl p-8 border border-blue-100">
              <h3 className="text-xl font-bold text-gray-900 mb-4">Productivity Tips</h3>
              <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
                <div className="bg-white p-4 rounded-lg shadow-sm">
                  <h4 className="font-semibold text-gray-800 mb-2">Prioritize Tasks</h4>
                  <p className="text-sm text-gray-600">Focus on high-impact tasks first to maximize your productivity.</p>
                </div>
                <div className="bg-white p-4 rounded-lg shadow-sm">
                  <h4 className="font-semibold text-gray-800 mb-2">Set Deadlines</h4>
                  <p className="text-sm text-gray-600">Establish realistic deadlines to stay on track with your goals.</p>
                </div>
                <div className="bg-white p-4 rounded-lg shadow-sm">
                  <h4 className="font-semibold text-gray-800 mb-2">Review Regularly</h4>
                  <p className="text-sm text-gray-600">Regular reviews help you adjust your approach and improve efficiency.</p>
                </div>
              </div>
            </div>
          </div>
        </div>
      </div>
    </Layout>
  );
};

export default AnalyticsPage;