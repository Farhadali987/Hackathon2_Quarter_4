import { NextApiRequest, NextApiResponse } from 'next';
import { z } from 'zod';

// Mock login implementation
export default async function handler(req: NextApiRequest, res: NextApiResponse) {
  if (req.method !== 'POST') {
    return res.status(405).json({ error: 'Method not allowed' });
  }

  try {
    // Define the validation schema for login
    const loginSchema = z.object({
      email: z.string().email('Invalid email format'),
      password: z.string().min(1, 'Password is required'),
    });

    // Validate the request body
    const validationResult = loginSchema.safeParse(req.body);

    if (!validationResult.success) {
      return res.status(400).json({
        error: {
          code: 'VALIDATION_ERROR',
          message: 'Invalid input data',
          details: validationResult.error.issues,
        },
      });
    }

    const { email, password } = validationResult.data;

    // In a real implementation, we would validate the user's credentials
    // For this mock, we'll just simulate a successful login
    console.log(`Mock login for: ${email}`);

    // Simulate a delay to mimic network request
    await new Promise(resolve => setTimeout(resolve, 500));

    // Return a mock success response in the format expected by the auth client
    res.status(200).json({
      user: {
        id: 'mock-user-id-' + Date.now(),
        email: email,
        name: email.split('@')[0], // Use part of email as name
        createdAt: new Date().toISOString(),
      },
      token: 'mock-jwt-token-' + Date.now(),
      message: 'Login successful',
    });
  } catch (error: any) {
    console.error('Login error:', error);

    res.status(500).json({
      error: {
        code: 'LOGIN_ERROR',
        message: 'An error occurred during login',
      },
    });
  }
}