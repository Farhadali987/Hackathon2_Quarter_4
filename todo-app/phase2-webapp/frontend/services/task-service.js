// Task service functions for API communication

const API_BASE_URL = process.env.NEXT_PUBLIC_BASE_URL || '';

/**
 * Fetch all tasks for the authenticated user
 * @returns {Promise<Array>} Array of task objects
 */
export async function getUserTasks() {
  const response = await fetch(`${API_BASE_URL}/api/tasks`, {
    method: 'GET',
    headers: {
      'Content-Type': 'application/json',
      'Authorization': `Bearer ${localStorage.getItem('authToken')}` // Or however you store the JWT
    },
  });

  if (!response.ok) {
    throw new Error(`Failed to fetch tasks: ${response.status}`);
  }

  const data = await response.json();
  return data.tasks || [];
}

/**
 * Create a new task
 * @param {Object} taskData - Task data to create
 * @param {string} taskData.title - Task title
 * @param {string} [taskData.description] - Task description
 * @param {string} [taskData.priority='medium'] - Task priority
 * @param {string} [taskData.dueDate] - Task due date
 * @param {Array<string>} [taskData.tags] - Task tags
 * @returns {Promise<Object>} Created task object
 */
export async function createTask(taskData) {
  const response = await fetch(`${API_BASE_URL}/api/tasks`, {
    method: 'POST',
    headers: {
      'Content-Type': 'application/json',
      'Authorization': `Bearer ${localStorage.getItem('authToken')}` // Or however you store the JWT
    },
    body: JSON.stringify(taskData),
  });

  if (!response.ok) {
    throw new Error(`Failed to create task: ${response.status}`);
  }

  return await response.json();
}

/**
 * Update an existing task
 * @param {string} taskId - ID of the task to update
 * @param {Object} taskUpdates - Fields to update
 * @returns {Promise<Object>} Updated task object
 */
export async function updateTask(taskId, taskUpdates) {
  const response = await fetch(`${API_BASE_URL}/api/tasks/${taskId}`, {
    method: 'PUT',
    headers: {
      'Content-Type': 'application/json',
      'Authorization': `Bearer ${localStorage.getItem('authToken')}` // Or however you store the JWT
    },
    body: JSON.stringify(taskUpdates),
  });

  if (!response.ok) {
    throw new Error(`Failed to update task: ${response.status}`);
  }

  return await response.json();
}

/**
 * Delete a task
 * @param {string} taskId - ID of the task to delete
 * @returns {Promise<Object>} Response object
 */
export async function deleteTask(taskId) {
  const response = await fetch(`${API_BASE_URL}/api/tasks/${taskId}`, {
    method: 'DELETE',
    headers: {
      'Content-Type': 'application/json',
      'Authorization': `Bearer ${localStorage.getItem('authToken')}` // Or however you store the JWT
    },
  });

  if (!response.ok) {
    throw new Error(`Failed to delete task: ${response.status}`);
  }

  return await response.json();
}

/**
 * Toggle task completion status
 * @param {string} taskId - ID of the task to toggle
 * @returns {Promise<Object>} Updated task object
 */
export async function toggleTaskCompletion(taskId) {
  const response = await fetch(`${API_BASE_URL}/api/tasks/${taskId}/toggle`, {
    method: 'PATCH',
    headers: {
      'Content-Type': 'application/json',
      'Authorization': `Bearer ${localStorage.getItem('authToken')}` // Or however you store the JWT
    },
  });

  if (!response.ok) {
    throw new Error(`Failed to toggle task completion: ${response.status}`);
  }

  return await response.json();
}