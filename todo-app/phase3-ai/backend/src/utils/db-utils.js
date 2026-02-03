// backend/src/utils/db-utils.js
// Database utility functions

import { PrismaClient } from '@prisma/client';

// Create a single instance of PrismaClient for the entire application
const prisma = new PrismaClient();

/**
 * Connect to the database
 * @returns {Promise<void>}
 */
export const connectDB = async () => {
  try {
    await prisma.$connect();
    console.log('Connected to database successfully');
  } catch (error) {
    console.error('Database connection failed:', error);
    process.exit(1); // Exit the process if unable to connect
  }
};

/**
 * Disconnect from the database
 * @returns {Promise<void>}
 */
export const disconnectDB = async () => {
  await prisma.$disconnect();
};

/**
 * Get the Prisma client instance
 * @returns {PrismaClient}
 */
export const getDbClient = () => {
  return prisma;
};

export default prisma;