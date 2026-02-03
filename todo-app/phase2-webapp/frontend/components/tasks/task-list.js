'use client';

import { useState } from 'react';
import { TaskItem } from '@/components/tasks/task-item';
import { updateTask, deleteTask } from '@/services/task-service';

export function TaskList({ tasks, onTaskUpdate }) {
  const [editingTaskId, setEditingTaskId] = useState(null);
  const [editingTaskData, setEditingTaskData] = useState({});

  const handleToggleComplete = async (taskId, currentStatus) => {
    try {
      await updateTask(taskId, { completed: !currentStatus });
      onTaskUpdate();
    } catch (error) {
      console.error('Failed to toggle task completion:', error);
    }
  };

  const handleDelete = async (taskId) => {
    try {
      await deleteTask(taskId);
      onTaskUpdate();
    } catch (error) {
      console.error('Failed to delete task:', error);
    }
  };

  const startEditing = (task) => {
    setEditingTaskId(task.id);
    setEditingTaskData({
      title: task.title,
      description: task.description || '',
      priority: task.priority,
      dueDate: task.dueDate ? new Date(task.dueDate).toISOString().split('T')[0] : '',
    });
  };

  const handleEditChange = (field, value) => {
    setEditingTaskData(prev => ({
      ...prev,
      [field]: value
    }));
  };

  const handleSaveEdit = async (taskId) => {
    try {
      await updateTask(taskId, editingTaskData);
      setEditingTaskId(null);
      setEditingTaskData({});
      onTaskUpdate();
    } catch (error) {
      console.error('Failed to update task:', error);
    }
  };

  const handleCancelEdit = () => {
    setEditingTaskId(null);
    setEditingTaskData({});
  };

  // Group tasks by completion status
  const activeTasks = tasks.filter(task => !task.completed);
  const completedTasks = tasks.filter(task => task.completed);

  return (
    <div className="space-y-4">
      {activeTasks.length > 0 && (
        <div>
          <h3 className="text-lg font-medium mb-2">Active Tasks</h3>
          <div className="space-y-2">
            {activeTasks.map(task => (
              <TaskItem
                key={task.id}
                task={task}
                isEditing={editingTaskId === task.id}
                editingData={editingTaskData}
                onToggleComplete={handleToggleComplete}
                onDelete={handleDelete}
                onStartEditing={startEditing}
                onEditChange={handleEditChange}
                onSaveEdit={handleSaveEdit}
                onCancelEdit={handleCancelEdit}
              />
            ))}
          </div>
        </div>
      )}

      {completedTasks.length > 0 && (
        <div>
          <h3 className="text-lg font-medium mb-2">Completed Tasks</h3>
          <div className="space-y-2">
            {completedTasks.map(task => (
              <TaskItem
                key={task.id}
                task={task}
                isEditing={editingTaskId === task.id}
                editingData={editingTaskData}
                onToggleComplete={handleToggleComplete}
                onDelete={handleDelete}
                onStartEditing={startEditing}
                onEditChange={handleEditChange}
                onSaveEdit={handleSaveEdit}
                onCancelEdit={handleCancelEdit}
              />
            ))}
          </div>
        </div>
      )}

      {tasks.length === 0 && (
        <div className="text-center py-8 text-gray-500">
          <p>No tasks yet. Create your first task!</p>
        </div>
      )}
    </div>
  );
}