import type { NextApiRequest, NextApiResponse } from 'next';

// This is a placeholder for Better Auth API routes
// Better Auth will handle authentication on the backend
export default async function handler(
  req: NextApiRequest,
  res: NextApiResponse
) {
  // Forward to backend auth endpoint
  const backendUrl = process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000';
  const path = Array.isArray(req.query.auth) ? req.query.auth.join('/') : req.query.auth;

  try {
    const headers: Record<string, string> = {
      'Content-Type': 'application/json',
    };

    // Copy relevant headers
    if (req.headers.authorization) {
      headers['Authorization'] = req.headers.authorization;
    }

    const response = await fetch(`${backendUrl}/api/auth/${path}`, {
      method: req.method,
      headers,
      body: req.method !== 'GET' ? JSON.stringify(req.body) : undefined,
    });

    const data = await response.json();
    res.status(response.status).json(data);
  } catch (error) {
    res.status(500).json({ error: 'Authentication error' });
  }
}