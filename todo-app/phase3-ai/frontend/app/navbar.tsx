'use client';

import Link from 'next/link';
import { usePathname } from 'next/navigation';
import { useAuth } from '@/contexts/AuthContext';

const Navbar = () => {
  const pathname = usePathname();
  const { user, loading, logout } = useAuth();

  const isActive = (path: string) => pathname === path;

  return (
    <nav className="bg-white/80 backdrop-blur-lg shadow-lg border-b border-purple-100 sticky top-0 z-50">
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        <div className="flex justify-between h-16">
          <div className="flex items-center">
            {/* Logo */}
            <Link href="/" className="flex items-center space-x-2 group">
              <div className="p-2 gradient-primary rounded-xl shadow-glow transform transition-all duration-300 group-hover:scale-110">
                <svg className="h-6 w-6 text-white" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                  <path strokeLinecap="round" strokeLinejoin="round" strokeWidth="2" d="M9 5H7a2 2 0 00-2 2v12a2 2 0 002 2h10a2 2 0 002-2V7a2 2 0 00-2-2h-2M9 5a2 2 0 002 2h2a2 2 0 002-2M9 5a2 2 0 012-2h2a2 2 0 012 2m-6 9l2 2 4-4" />
                </svg>
              </div>
              <span className="text-xl font-bold text-transparent bg-clip-text bg-gradient-to-r from-purple-600 to-pink-600">
                Todo App
              </span>
            </Link>

            {/* Navigation Links */}
            <div className="ml-10 flex space-x-2">
              <Link
                href="/dashboard"
                className={`text-gray-700 hover:text-purple-600 hover:bg-purple-50 px-4 py-2 rounded-xl font-medium transition-all duration-300 transform hover:scale-105 ${
                  isActive('/dashboard') ? 'bg-purple-100 text-purple-700' : ''
                }`}
              >
                Dashboard
              </Link>
              <Link
                href="/chat"
                className={`text-gray-700 hover:text-purple-600 hover:bg-purple-50 px-4 py-2 rounded-xl font-medium transition-all duration-300 transform hover:scale-105 ${
                  isActive('/chat') ? 'bg-purple-100 text-purple-700' : ''
                }`}
              >
                AI Chat
              </Link>
              <Link
                href="/tasks"
                className={`text-gray-700 hover:text-purple-600 hover:bg-purple-50 px-4 py-2 rounded-xl font-medium transition-all duration-300 transform hover:scale-105 ${
                  isActive('/tasks') ? 'bg-purple-100 text-purple-700' : ''
                }`}
              >
                Tasks
              </Link>
              <Link
                href="/analytics"
                className={`text-gray-700 hover:text-purple-600 hover:bg-purple-50 px-4 py-2 rounded-xl font-medium transition-all duration-300 transform hover:scale-105 ${
                  isActive('/analytics') ? 'bg-purple-100 text-purple-700' : ''
                }`}
              >
                Analytics
              </Link>
              <Link
                href="/profile"
                className={`text-gray-700 hover:text-purple-600 hover:bg-purple-50 px-4 py-2 rounded-xl font-medium transition-all duration-300 transform hover:scale-105 ${
                  isActive('/profile') ? 'bg-purple-100 text-purple-700' : ''
                }`}
              >
                Profile
              </Link>
            </div>
          </div>

          {/* User Section */}
          <div className="flex items-center">
            {loading ? (
              <div className="flex items-center space-x-2">
                <svg className="animate-spin h-5 w-5 text-purple-600" fill="none" viewBox="0 0 24 24">
                  <circle className="opacity-25" cx="12" cy="12" r="10" stroke="currentColor" strokeWidth="4"></circle>
                  <path className="opacity-75" fill="currentColor" d="M4 12a8 8 0 018-8V0C5.373 0 0 5.373 0 12h4zm2 5.291A7.962 7.962 0 014 12H0c0 3.042 1.135 5.824 3 7.938l3-2.647z"></path>
                </svg>
                <span className="text-gray-600">Loading...</span>
              </div>
            ) : user ? (
              <div className="flex items-center space-x-4">
                <div className="flex items-center space-x-2 bg-gradient-to-r from-purple-50 to-pink-50 px-4 py-2 rounded-xl border border-purple-200">
                  <div className="w-2 h-2 bg-green-500 rounded-full animate-pulse"></div>
                  <span className="text-sm font-medium text-gray-700">{user.email}</span>
                </div>
                <button
                  onClick={logout}
                  className="group relative inline-flex items-center px-4 py-2 border border-transparent text-sm font-medium rounded-xl text-white gradient-secondary shadow-glow-hover transition-all duration-300 transform hover:scale-105"
                >
                  <svg className="mr-2 h-4 w-4" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                    <path strokeLinecap="round" strokeLinejoin="round" strokeWidth="2" d="M17 16l4-4m0 0l-4-4m4 4H7m6 4v1a3 3 0 01-3 3H6a3 3 0 01-3-3V7a3 3 0 013-3h4a3 3 0 013 3v1" />
                  </svg>
                  Logout
                </button>
              </div>
            ) : (
              <div className="flex space-x-3">
                <Link
                  href="/signin"
                  className="text-gray-700 hover:text-purple-600 hover:bg-purple-50 px-4 py-2 rounded-xl font-medium transition-all duration-300"
                >
                  Sign In
                </Link>
                <Link
                  href="/signup"
                  className="gradient-primary text-white px-4 py-2 rounded-xl text-sm font-medium shadow-glow-hover transition-all duration-300 transform hover:scale-105"
                >
                  Sign Up
                </Link>
              </div>
            )}
          </div>
        </div>
      </div>
    </nav>
  );
};

export default Navbar;