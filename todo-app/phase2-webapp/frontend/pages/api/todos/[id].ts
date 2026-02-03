import { NextApiRequest, NextApiResponse } from 'next';

const BACKEND_URL = process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000';

export default async function handler(req: NextApiRequest, res: NextApiResponse) {
  // Get authorization header
  const authHeader = req.headers.authorization;

  if (!authHeader) {
    return res.status(401).json({
      error: {
        code: 'UNAUTHORIZED',
        message: 'User not authenticated',
      },
    });
  }

  try {
    const { id } = req.query;

    if (typeof id !== 'string') {
      return res.status(400).json({
        error: {
          code: 'INVALID_ID',
          message: 'Invalid todo ID',
        },
      });
    }

    // Proxy request to FastAPI backend
    const backendResponse = await fetch(`${BACKEND_URL}/api/todos/${id}`, {
      method: req.method as string,
      headers: {
        'Authorization': authHeader,
        'Content-Type': 'application/json',
      },
      body: req.body ? JSON.stringify(req.body) : undefined,
    });

    if (!backendResponse.ok) {
      if (backendResponse.status === 401) {
        return res.status(401).json({
          error: {
            code: 'UNAUTHORIZED',
            message: 'User not authenticated',
          },
        });
      }
      if (backendResponse.status === 404) {
        return res.status(404).json({
          error: {
            code: 'NOT_FOUND',
            message: 'Todo not found',
          },
        });
      }
      throw new Error(`Backend returned ${backendResponse.status}`);
    }

    const data = await backendResponse.json();
    res.status(200).json(data);
  } catch (error: any) {
    console.error('Todo operation error:', error);

    res.status(500).json({
      error: {
        code: 'TODO_OPERATION_ERROR',
        message: 'An error occurred while performing the operation',
      },
    });
  }
}