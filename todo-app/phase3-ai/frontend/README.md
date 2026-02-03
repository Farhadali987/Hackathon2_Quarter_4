# Todo App with AI Assistant - Frontend

This is the frontend for the Todo App with AI Assistant, built with Next.js and integrated with a FastAPI backend.

## Features

- Conversational task management using AI
- Natural language processing for task commands
- Real-time task updates
- Voice input support
- Responsive design

## Prerequisites

- Node.js (v16 or higher)
- npm or yarn
- Running backend server (FastAPI)

## Setup Instructions

1. Clone the repository:
```bash
git clone <repository-url>
cd todo-app/frontend
```

2. Install dependencies:
```bash
npm install
```

3. Create a `.env.local` file in the root of the frontend directory with the following content:
```env
# Backend API URL
BACKEND_API_URL=http://localhost:8000

# OpenAI Domain Key (for authentication)
NEXT_PUBLIC_OPENAI_DOMAIN_KEY=your_openai_domain_key_here

# Frontend API URL
NEXT_PUBLIC_API_URL=http://localhost:8000
```

4. Start the development server:
```bash
npm run dev
```

5. Visit `http://localhost:3000` in your browser

## Available Scripts

- `npm run dev` - Start the development server
- `npm run build` - Build the application for production
- `npm run start` - Start the production server
- `npm run lint` - Run ESLint to check for code issues

## Project Structure

```
frontend/
├── app/                 # Next.js App Router pages
│   ├── api/             # API routes
│   ├── chat/            # Chat interface page
│   ├── dashboard/       # Dashboard page
│   ├── signin/          # Sign in page
│   ├── signup/          # Sign up page
│   ├── tasks/           # Tasks page
│   ├── layout.tsx       # Root layout
│   ├── navbar.tsx       # Navigation bar
│   └── page.tsx         # Home page
├── components/          # Reusable components
├── contexts/            # React contexts
├── hooks/               # Custom hooks
├── lib/                 # Utility functions
├── public/              # Static assets
├── services/            # API services
├── styles/              # Global styles
└── ...
```

## API Integration

The frontend communicates with the backend through:

1. Direct API calls to `/api/todos/*` endpoints for task management
2. The `/api/chat` endpoint which forwards requests to the AI backend
3. Authentication endpoints at `/api/auth/*`

## Troubleshooting

### Common Issues

1. **API Connection Errors**: Ensure the backend server is running on the specified port (default: 8000)

2. **Authentication Issues**: Check that your token is valid and hasn't expired

3. **Voice Recognition Not Working**: Voice recognition only works over HTTPS or localhost in most browsers

4. **Environment Variables Missing**: Make sure all required environment variables are set in `.env.local`

### Development Tips

- Use the development server (`npm run dev`) for hot reloading
- Check browser console for JavaScript errors
- Monitor network tab for API request/response details
- Use the TaskContext to manage global task state

## Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add some amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## License

This project is licensed under the MIT License.