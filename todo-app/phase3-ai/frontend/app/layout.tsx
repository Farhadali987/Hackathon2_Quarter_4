'use client';

import '../styles/globals.css';
import { AuthProvider } from '@/contexts/AuthContext';
import Navbar from './navbar';
import { TaskProvider } from '@/contexts/TaskContext';

export default function RootLayout({
  children,
}: {
  children: React.ReactNode;
}) {
  return (
    <html lang="en">
      <body className="min-h-screen bg-gradient-to-br from-gray-50 via-purple-50 to-pink-50">
        <AuthProvider>
          <Navbar />
          <main>
            <TaskProvider>
              {children}
            </TaskProvider>
          </main>
        </AuthProvider>
      </body>
    </html>
  );
}