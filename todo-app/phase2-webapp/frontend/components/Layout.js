// components/Layout.js
import { useState } from 'react';
import Head from 'next/head';
import Link from 'next/link';
import { useAuth } from '../contexts/AuthContext';

const Layout = ({ children, title = 'Todo Application' }) => {
  const [sidebarOpen, setSidebarOpen] = useState(false);
  const { user, logout } = useAuth();

  const navigation = [
    { name: 'Dashboard', href: '/' },
    { name: 'Todos', href: '/todos' },
    { name: 'Completed', href: '/completed' },
    { name: 'AI Assistant', href: '/ai' },
  ];

  const userNavigation = [
    { name: 'Your Profile', href: '/profile' },
    { name: 'Settings', href: '/settings' },
    { name: 'Sign out', onClick: logout },
  ];

  return (
    <>
      <Head>
        <title>{title} - Todo Application</title>
        <meta name="description" content="Todo application with AI features" />
        <link rel="icon" href="/favicon.ico" />
      </Head>

      <div className="min-h-full">
        {/* Top Navigation Bar */}
        <nav className="bg-white border-b border-gray-200">
          <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
            <div className="flex justify-between h-16">
              <div className="flex">
                <div className="flex-shrink-0 flex items-center">
                  <div className="h-8 w-8 rounded-full bg-primary-500 flex items-center justify-center">
                    <span className="text-white font-bold">T</span>
                  </div>
                  <span className="ml-2 text-xl font-bold text-gray-900">TodoApp</span>
                </div>
                <div className="hidden sm:ml-6 sm:flex sm:space-x-8">
                  {navigation.map((item) => (
                    <Link
                      key={item.name}
                      href={item.href}
                      className="border-transparent text-gray-500 hover:border-gray-300 hover:text-gray-700 inline-flex items-center px-1 pt-1 border-b-2 text-sm font-medium"
                    >
                      {item.name}
                    </Link>
                  ))}
                </div>
              </div>
              
              {/* User menu */}
              {user && (
                <div className="hidden sm:ml-6 sm:flex sm:items-center">
                  <div className="ml-3 relative">
                    <div className="flex items-center">
                      <button
                        type="button"
                        className="bg-white rounded-full flex text-sm focus:outline-none"
                      >
                        <span className="sr-only">Open user menu</span>
                        <div className="h-8 w-8 rounded-full bg-primary-500 flex items-center justify-center">
                          <span className="text-white font-medium">
                            {user.name.charAt(0).toUpperCase()}
                          </span>
                        </div>
                      </button>
                      <span className="ml-2 text-sm font-medium text-gray-700 hidden md:block">
                        {user.name}
                      </span>
                    </div>
                  </div>
                </div>
              )}
            </div>
          </div>
        </nav>

        <div className="py-6">
          <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
            <div className="md:flex md:items-center md:justify-between">
              <div className="flex-1 min-w-0">
                <h1 className="text-2xl font-bold leading-7 text-gray-900 sm:text-3xl sm:truncate">
                  {title}
                </h1>
              </div>
            </div>
          </div>
          <div className="max-w-7xl mx-auto px-4 sm:px-6 md:px-8">
            {/* Content */}
            {children}
          </div>
        </div>
      </div>
    </>
  );
};

export default Layout;