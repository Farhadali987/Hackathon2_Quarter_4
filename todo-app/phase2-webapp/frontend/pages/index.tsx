import React from 'react';
import Layout from '@/components/layout/Layout';
import Link from 'next/link';

const HomePage: React.FC = () => {
  return (
    <Layout>
      <div className="relative overflow-hidden">
        {/* Animated gradient background */}
        <div className="absolute inset-0 gradient-animated opacity-10 -z-10"></div>

        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          {/* Hero Section */}
          <div className="text-center py-16 sm:py-20 animate-fadeIn">
            <div className="inline-block mb-4">
              <span className="inline-flex items-center px-4 py-2 rounded-full text-sm font-medium bg-gradient-to-r from-purple-100 to-pink-100 text-purple-800 animate-scaleIn">
                ✨ Modern Task Management
              </span>
            </div>

            <h1 className="text-5xl font-extrabold text-transparent bg-clip-text bg-gradient-to-r from-purple-600 via-pink-600 to-blue-600 sm:text-6xl sm:tracking-tight lg:text-7xl animate-slideIn">
              Todo App Phase II
            </h1>

            <p className="mt-6 max-w-2xl mx-auto text-xl text-gray-600 leading-relaxed animate-fadeIn">
              A powerful full-stack web application for managing your tasks with
              <span className="font-semibold text-purple-600"> secure authentication</span> and
              <span className="font-semibold text-blue-600"> persistent storage</span>.
            </p>

            <div className="mt-12 flex justify-center space-x-4 animate-scaleIn">
              <Link
                href="/signup"
                className="group relative inline-flex items-center px-8 py-4 border border-transparent text-base font-medium rounded-xl text-white gradient-primary shadow-glow-hover transform transition-all duration-300 hover:scale-105"
              >
                <span className="relative z-10">Get started</span>
                <svg className="ml-2 -mr-1 w-5 h-5 group-hover:translate-x-1 transition-transform" fill="currentColor" viewBox="0 0 20 20">
                  <path fillRule="evenodd" d="M10.293 3.293a1 1 0 011.414 0l6 6a1 1 0 010 1.414l-6 6a1 1 0 01-1.414-1.414L14.586 11H3a1 1 0 110-2h11.586l-4.293-4.293a1 1 0 010-1.414z" clipRule="evenodd" />
                </svg>
              </Link>

              <Link
                href="/signin"
                className="inline-flex items-center px-8 py-4 border-2 border-purple-600 text-base font-medium rounded-xl text-purple-700 bg-white hover:bg-purple-50 transform transition-all duration-300 hover:scale-105 hover:shadow-lg"
              >
                Sign in
              </Link>
            </div>
          </div>

          {/* Features Grid */}
          <div className="mt-20 pb-16 grid grid-cols-1 gap-8 sm:grid-cols-2 lg:grid-cols-3">
            <div className="bg-white p-8 rounded-2xl shadow-lg card-hover animate-fadeIn border border-purple-100">
              <div className="flex flex-col items-center text-center">
                <div className="flex-shrink-0 gradient-primary rounded-2xl p-4 shadow-glow mb-4">
                  <svg className="h-8 w-8 text-white" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                    <path strokeLinecap="round" strokeLinejoin="round" strokeWidth="2" d="M9 5H7a2 2 0 00-2 2v12a2 2 0 002 2h10a2 2 0 002-2V7a2 2 0 00-2-2h-2M9 5a2 2 0 002 2h2a2 2 0 002-2M9 5a2 2 0 012-2h2a2 2 0 012 2" />
                  </svg>
                </div>
                <h3 className="text-xl font-bold text-gray-900 mb-3">Task Management</h3>
                <p className="text-base text-gray-600 leading-relaxed">
                  Create, read, update, and delete todos with ease. Mark tasks as complete when finished with intuitive controls.
                </p>
              </div>
            </div>

            <div className="bg-white p-8 rounded-2xl shadow-lg card-hover animate-fadeIn border border-pink-100" style={{animationDelay: '0.1s'}}>
              <div className="flex flex-col items-center text-center">
                <div className="flex-shrink-0 gradient-secondary rounded-2xl p-4 shadow-glow mb-4">
                  <svg className="h-8 w-8 text-white" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                    <path strokeLinecap="round" strokeLinejoin="round" strokeWidth="2" d="M12 15v2m-6 4h12a2 2 0 002-2v-6a2 2 0 00-2-2H6a2 2 0 00-2 2v6a2 2 0 002 2zm10-10V7a4 4 0 00-8 0v4h8z" />
                  </svg>
                </div>
                <h3 className="text-xl font-bold text-gray-900 mb-3">Secure Authentication</h3>
                <p className="text-base text-gray-600 leading-relaxed">
                  Register and sign in securely with email and password. Your data is protected with industry-standard encryption.
                </p>
              </div>
            </div>

            <div className="bg-white p-8 rounded-2xl shadow-lg card-hover animate-fadeIn border border-blue-100" style={{animationDelay: '0.2s'}}>
              <div className="flex flex-col items-center text-center">
                <div className="flex-shrink-0 gradient-success rounded-2xl p-4 shadow-glow mb-4">
                  <svg className="h-8 w-8 text-white" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                    <path strokeLinecap="round" strokeLinejoin="round" strokeWidth="2" d="M4 5a1 1 0 011-1h14a1 1 0 011 1v2a1 1 0 01-1 1H5a1 1 0 01-1-1V5zM4 13a1 1 0 011-1h6a1 1 0 011 1v6a1 1 0 01-1 1H5a1 1 0 01-1-1v-6zM16 13a1 1 0 011-1h2a1 1 0 011 1v6a1 1 0 01-1 1h-2a1 1 0 01-1-1v-6z" />
                  </svg>
                </div>
                <h3 className="text-xl font-bold text-gray-900 mb-3">Persistent Storage</h3>
                <p className="text-base text-gray-600 leading-relaxed">
                  Your todos are securely stored in a database and accessible from any device, anytime, anywhere.
                </p>
              </div>
            </div>
          </div>
        </div>
      </div>
    </Layout>
  );
};

export default HomePage;