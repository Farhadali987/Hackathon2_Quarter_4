// backend/src/routes/task-routes.js
// API routes for task management

import express from 'express';
import { PrismaClient } from '@prisma/client';
import { verifyToken } from '../middleware/auth-middleware';

const router = express.Router();
const prisma = new PrismaClient();

// GET /api/tasks - Get all tasks for the authenticated user
router.get('/', verifyToken, async (req, res) => {
  try {
    const userId = req.user.id;
    const { status, sortBy = 'createdAt', sortOrder = 'desc', page = 1, limit = 10 } = req.query;

    // Build query filters
    const whereClause = { userId };
    
    if (status && status !== 'all') {
      whereClause.completed = status === 'completed';
    }

    // Define sort options
    const orderBy = {};
    orderBy[sortBy] = sortOrder;

    // Fetch tasks with filters and pagination
    const tasks = await prisma.task.findMany({
      where: whereClause,
      orderBy,
      skip: (parseInt(page) - 1) * parseInt(limit),
      take: parseInt(limit),
    });

    // Count total tasks for pagination metadata
    const totalCount = await prisma.task.count({
      where: whereClause,
    });

    const totalPages = Math.ceil(totalCount / parseInt(limit));

    res.json({
      tasks,
      totalCount,
      currentPage: parseInt(page),
      totalPages,
    });
  } catch (error) {
    console.error('Error fetching tasks:', error);
    res.status(500).json({ message: 'Internal server error' });
  }
});

// POST /api/tasks - Create a new task
router.post('/', verifyToken, async (req, res) => {
  try {
    const userId = req.user.id;
    const { title, description, priority = 'medium', tags, dueDate } = req.body;

    // Validate required fields
    if (!title || title.trim().length === 0) {
      return res.status(400).json({ message: 'Title is required' });
    }

    // Create the task
    const task = await prisma.task.create({
      data: {
        title: title.trim(),
        description: description || null,
        priority,
        tags: tags && tags.length > 0 ? { set: tags } : undefined,
        dueDate: dueDate ? new Date(dueDate) : null,
        userId,
      },
    });

    res.status(201).json(task);
  } catch (error) {
    console.error('Error creating task:', error);
    res.status(500).json({ message: 'Internal server error' });
  }
});

// GET /api/tasks/:id - Get a specific task
router.get('/:id', verifyToken, async (req, res) => {
  try {
    const userId = req.user.id;
    const taskId = req.params.id;

    // Fetch the specific task
    const task = await prisma.task.findUnique({
      where: {
        id: taskId,
        userId, // Ensure user can only access their own tasks
      },
    });

    if (!task) {
      return res.status(404).json({ message: 'Task not found' });
    }

    res.json(task);
  } catch (error) {
    console.error('Error fetching task:', error);
    res.status(500).json({ message: 'Internal server error' });
  }
});

// PUT /api/tasks/:id - Update a task
router.put('/:id', verifyToken, async (req, res) => {
  try {
    const userId = req.user.id;
    const taskId = req.params.id;
    const { title, description, completed, priority, tags, dueDate } = req.body;

    // Verify that the task belongs to the user
    const existingTask = await prisma.task.findUnique({
      where: {
        id: taskId,
        userId,
      },
    });

    if (!existingTask) {
      return res.status(404).json({ message: 'Task not found or unauthorized' });
    }

    // Update the task
    const updatedTask = await prisma.task.update({
      where: { id: taskId },
      data: {
        title: title !== undefined ? title.trim() : undefined,
        description: description !== undefined ? description : undefined,
        completed: completed !== undefined ? completed : undefined,
        priority: priority !== undefined ? priority : undefined,
        tags: tags !== undefined && tags.length > 0 ? { set: tags } : undefined,
        dueDate: dueDate !== undefined ? new Date(dueDate) : undefined,
      },
    });

    res.json(updatedTask);
  } catch (error) {
    console.error('Error updating task:', error);
    res.status(500).json({ message: 'Internal server error' });
  }
});

// DELETE /api/tasks/:id - Delete a task
router.delete('/:id', verifyToken, async (req, res) => {
  try {
    const userId = req.user.id;
    const taskId = req.params.id;

    // Verify that the task belongs to the user before deleting
    const existingTask = await prisma.task.findUnique({
      where: {
        id: taskId,
        userId,
      },
    });

    if (!existingTask) {
      return res.status(404).json({ message: 'Task not found or unauthorized' });
    }

    // Delete the task
    await prisma.task.delete({
      where: { id: taskId },
    });

    res.json({ message: 'Task deleted successfully', success: true });
  } catch (error) {
    console.error('Error deleting task:', error);
    res.status(500).json({ message: 'Internal server error' });
  }
});

// PATCH /api/tasks/:id/toggle - Toggle task completion status
router.patch('/:id/toggle', verifyToken, async (req, res) => {
  try {
    const userId = req.user.id;
    const taskId = req.params.id;

    // Verify that the task belongs to the user
    const existingTask = await prisma.task.findUnique({
      where: {
        id: taskId,
        userId,
      },
    });

    if (!existingTask) {
      return res.status(404).json({ message: 'Task not found or unauthorized' });
    }

    // Toggle the completion status
    const updatedTask = await prisma.task.update({
      where: { id: taskId },
      data: {
        completed: !existingTask.completed,
      },
    });

    res.json(updatedTask);
  } catch (error) {
    console.error('Error toggling task completion:', error);
    res.status(500).json({ message: 'Internal server error' });
  }
});

export default router;