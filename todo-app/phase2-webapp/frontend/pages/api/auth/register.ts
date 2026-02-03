import { NextApiRequest, NextApiResponse } from 'next';
import { z } from 'zod';

// Mock registration implementation
export default async function handler(req: NextApiRequest, res: NextApiResponse) {
  if (req.method !== 'POST') {
    return res.status(405).json({ error: 'Method not allowed' });
  }

  try {
    // Define the validation schema for registration
    const registerSchema = z.object({
      email: z.string().email('Invalid email format'),
      password: z.string().min(8, 'Password must be at least 8 characters'),
    });

    // Validate the request body
    const validationResult = registerSchema.safeParse(req.body);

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

    // In a real implementation, we would create the user in the database
    // For this mock, we'll just simulate a successful registration
    console.log(`Mock registration for: ${email}`);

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
      message: 'Registration successful',
    });
  } catch (error: any) {
    console.error('Registration error:', error);

    res.status(500).json({
      error: {
        code: 'REGISTRATION_ERROR',
        message: 'An error occurred during registration',
      },
    });
  }
}