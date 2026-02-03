import { NextApiRequest, NextApiResponse } from 'next';
import { z } from 'zod';

const BACKEND_URL = process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000';

// Define the validation schema for creating a todo
const createTodoSchema = z.object({
  title: z.string().min(1, 'Title is required').max(100, 'Title must be at most 100 characters'),
  description: z.string().max(500, 'Description must be at most 500 characters').optional(),
});

export default async function handler(req: NextApiRequest, res: NextApiResponse) {
  if (req.method !== 'POST') {
    return res.status(405).json({ error: 'Method not allowed' });
  }

  try {
    // Validate the request body
    const validationResult = createTodoSchema.safeParse(req.body);

    if (!validationResult.success) {
      return res.status(400).json({
        error: {
          code: 'VALIDATION_ERROR',
          message: 'Invalid input data',
          details: validationResult.error.issues,
        },
      });
    }

    const { title, description } = validationResult.data;

    // Proxy request to FastAPI backend
    const backendResponse = await fetch(`${BACKEND_URL}/api/todos`, {
      method: 'POST',
      headers: {
        'Authorization': req.headers.authorization || '',
        'Content-Type': 'application/json',
      },
      body: JSON.stringify({ title, description }),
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
      throw new Error(`Backend returned ${backendResponse.status}`);
    }

    const data = await backendResponse.json();
    res.status(201).json(data);
  } catch (error: any) {
    console.error('Create todo error:', error);

    res.status(500).json({
      error: {
        code: 'CREATE_TODO_ERROR',
        message: 'An error occurred while creating the todo',
      },
    });
  }
}