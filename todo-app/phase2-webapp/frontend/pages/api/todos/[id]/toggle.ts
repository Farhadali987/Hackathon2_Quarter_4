import { NextApiRequest, NextApiResponse } from 'next';

const BACKEND_URL = process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000';

export default async function handler(req: NextApiRequest, res: NextApiResponse) {
  const { id } = req.query;

  if (typeof id !== 'string') {
    return res.status(400).json({
      error: {
        code: 'INVALID_ID',
        message: 'Todo ID is required',
      },
    });
  }

  if (req.method !== 'PATCH') {
    return res.status(405).json({ error: 'Method not allowed' });
  }

  try {
    // Get the completion status from the request body
    const { completed } = req.body;

    // Toggle the completion status via backend (using /complete endpoint)
    const backendResponse = await fetch(`${BACKEND_URL}/api/todos/${id}/complete`, {
      method: 'PATCH',
      headers: {
        'Authorization': req.headers.authorization || '',
        'Content-Type': 'application/json',
      },
      body: JSON.stringify({ completed }),
    });

    if (!backendResponse.ok) {
      if (backendResponse.status === 404) {
        return res.status(404).json({
          error: {
            code: 'TODO_NOT_FOUND',
            message: 'Todo not found or does not belong to user',
          },
        });
      }
      if (backendResponse.status === 401) {
        return res.status(401).json({
          error: {
            code: 'UNAUTHORIZED',
            message: 'User not authenticated',
          },
        });
      }
      throw new Error(`Backend returned ${backendResponse.status}`);
    }

    const data = await backendResponse.json();
    res.status(200).json(data);
  } catch (error: any) {
    console.error('Toggle todo error:', error);

    res.status(500).json({
      error: {
        code: 'TOGGLE_TODO_ERROR',
        message: 'An error occurred while toggling the todo',
      },
    });
  }
}