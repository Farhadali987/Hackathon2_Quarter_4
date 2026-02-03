import Head from 'next/head'
import TaskList from '@/components/TaskList'

export default function Home() {
  return (
    <>
      <Head>
        <title>Todo App - Phase V</title>
        <meta name="description" content="Cloud-native todo application with real-time updates" />
        <meta name="viewport" content="width=device-width, initial-scale=1" />
        <link rel="icon" href="/favicon.ico" />
      </Head>
      <main className="min-h-screen bg-gradient-to-br from-blue-50 to-indigo-100">
        <div className="container mx-auto py-8">
          <header className="mb-8 text-center">
            <h1 className="text-4xl font-bold text-gray-800 mb-2">
              📋 Todo App - Phase V
            </h1>
            <p className="text-gray-600">
              Cloud-Native • Event-Driven • Real-Time Sync
            </p>
          </header>
          <TaskList />
        </div>
      </main>
    </>
  )
}
