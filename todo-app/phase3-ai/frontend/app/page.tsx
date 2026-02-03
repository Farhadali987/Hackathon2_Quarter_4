import Link from 'next/link';

export default function HomePage() {
  return (
    <div className="min-h-screen bg-gradient-to-br from-gray-50 via-purple-50 to-pink-50 flex flex-col items-center justify-center p-4">
      <div className="max-w-2xl w-full bg-white rounded-2xl shadow-xl p-8 text-center card-hover">
        <h1 className="text-4xl font-bold text-transparent bg-clip-text bg-gradient-to-r from-purple-600 to-pink-600 mb-6">
          Todo App with AI Assistant
        </h1>
        <p className="text-gray-600 mb-8 text-lg">
          Manage your tasks with the power of AI. Natural language processing makes task management easier than ever.
        </p>
        <div className="space-y-4">
          <Link
            href="/chat"
            className="block bg-gradient-to-r from-purple-600 to-pink-600 hover:from-purple-700 hover:to-pink-700 text-white font-medium py-3 px-6 rounded-xl shadow-md transition-all duration-300 transform hover:scale-105"
          >
            Open AI Chat Assistant
          </Link>
          <Link
            href="/dashboard"
            className="block bg-gradient-to-r from-blue-500 to-indigo-600 hover:from-blue-600 hover:to-indigo-700 text-white font-medium py-3 px-6 rounded-xl shadow-md transition-all duration-300 transform hover:scale-105"
          >
            View Dashboard
          </Link>
          <Link
            href="/tasks"
            className="block bg-gradient-to-r from-green-500 to-teal-600 hover:from-green-600 hover:to-teal-700 text-white font-medium py-3 px-6 rounded-xl shadow-md transition-all duration-300 transform hover:scale-105"
          >
            View All Tasks
          </Link>
        </div>
      </div>
    </div>
  );
}