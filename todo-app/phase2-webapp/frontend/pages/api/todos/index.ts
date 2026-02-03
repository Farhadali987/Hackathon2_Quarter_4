import { NextApiRequest, NextApiResponse } from 'next';

const BACKEND_URL = process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000';

export default async function handler(req: NextApiRequest, res: NextApiResponse) {
  if (req.method !== 'GET') {
    return res.status(405).json({ error: 'Method not allowed' });
  }

  try {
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

    // Get query parameters
    const { status = 'all', priority, due_date_from, due_date_to, search, sort, page, limit } = req.query;

    // Build query string
    const queryParams = new URLSearchParams();
    if (status && status !== 'all') queryParams.append('status', String(status));
    if (priority) queryParams.append('priority', String(priority));
    if (due_date_from) queryParams.append('due_date_from', String(due_date_from));
    if (due_date_to) queryParams.append('due_date_to', String(due_date_to));
    if (search) queryParams.append('search', String(search));
    if (sort) queryParams.append('sort', String(sort));
    if (page) queryParams.append('page', String(page));
    if (limit) queryParams.append('limit', String(limit));

    const queryString = queryParams.toString();
    const apiUrl = `${BACKEND_URL}/api/todos${queryString ? '?' + queryString : ''}`;

    // Proxy request to FastAPI backend
    const backendResponse = await fetch(apiUrl, {
      method: 'GET',
      headers: {
        'Authorization': authHeader,
        'Content-Type': 'application/json',
      },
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
    res.status(200).json(data);
  } catch (error: any) {
    console.error('Get todos error:', error);

    res.status(500).json({
      error: {
        code: 'GET_TODOS_ERROR',
        message: 'An error occurred while retrieving todos',
      },
    });
  }
}