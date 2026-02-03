import { NextApiRequest, NextApiResponse } from 'next';

// Mock logout implementation
export default async function handler(req: NextApiRequest, res: NextApiResponse) {
  if (req.method !== 'POST') {
    return res.status(405).json({ error: 'Method not allowed' });
  }

  try {
    // In a real implementation, we would invalidate the user's session
    // For this mock, we'll just simulate a successful logout
    console.log('Mock logout called');

    // Simulate a delay to mimic network request
    await new Promise(resolve => setTimeout(resolve, 300));

    // Return a mock success response
    res.status(200).json({
      message: 'Logout successful',
    });
  } catch (error: any) {
    console.error('Logout error:', error);

    res.status(500).json({
      error: {
        code: 'LOGOUT_ERROR',
        message: 'An error occurred during logout',
      },
    });
  }
}