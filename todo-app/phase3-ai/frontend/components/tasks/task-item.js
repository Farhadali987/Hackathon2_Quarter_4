'use client';

import { useState } from 'react';
import { Button } from '@/components/ui/button';
import { Input } from '@/components/ui/input';
import { Textarea } from '@/components/ui/textarea';

export function TaskItem({
  task,
  isEditing,
  editingData,
  onToggleComplete,
  onDelete,
  onStartEditing,
  onEditChange,
  onSaveEdit,
  onCancelEdit
}) {
  const [showDetails, setShowDetails] = useState(false);

  const formatDate = (dateString) => {
    if (!dateString) return '';
    const date = new Date(dateString);
    return date.toLocaleDateString();
  };

  const getPriorityColor = (priority) => {
    switch (priority) {
      case 'high': return 'text-red-600';
      case 'medium': return 'text-yellow-600';
      case 'low': return 'text-green-600';
      default: return 'text-gray-600';
    }
  };

  if (isEditing) {
    return (
      <div className="border rounded-lg p-4 bg-blue-50">
        <div className="mb-2">
          <Input
            value={editingData.title || ''}
            onChange={(e) => onEditChange('title', e.target.value)}
            placeholder="Task title"
          />
        </div>
        
        <div className="mb-2">
          <Textarea
            value={editingData.description || ''}
            onChange={(e) => onEditChange('description', e.target.value)}
            placeholder="Task description"
          />
        </div>
        
        <div className="grid grid-cols-2 gap-2 mb-2">
          <div>
            <label className="block text-sm font-medium mb-1">Priority</label>
            <select
              value={editingData.priority || 'medium'}
              onChange={(e) => onEditChange('priority', e.target.value)}
              className="w-full rounded-md border border-input bg-transparent px-3 py-2 text-sm shadow-sm"
            >
              <option value="low">Low</option>
              <option value="medium">Medium</option>
              <option value="high">High</option>
            </select>
          </div>
          
          <div>
            <label className="block text-sm font-medium mb-1">Due Date</label>
            <Input
              type="date"
              value={editingData.dueDate || ''}
              onChange={(e) => onEditChange('dueDate', e.target.value)}
            />
          </div>
        </div>
        
        <div className="flex space-x-2">
          <Button 
            type="button" 
            onClick={() => onSaveEdit(task.id)}
            className="flex-1"
          >
            Save
          </Button>
          <Button 
            type="button" 
            variant="outline" 
            onClick={onCancelEdit}
            className="flex-1"
          >
            Cancel
          </Button>
        </div>
      </div>
    );
  }

  return (
    <div className={`border rounded-lg p-4 ${task.completed ? 'bg-gray-100' : 'bg-white'}`}>
      <div className="flex items-start justify-between">
        <div className="flex items-start space-x-2 flex-1">
          <input
            type="checkbox"
            checked={task.completed}
            onChange={() => onToggleComplete(task.id, task.completed)}
            className="mt-1 h-4 w-4 rounded border-gray-300 text-indigo-600 focus:ring-indigo-500"
          />
          <div className="flex-1">
            <div className="flex items-center space-x-2">
              <h3 className={`font-medium ${task.completed ? 'line-through text-gray-500' : 'text-gray-900'}`}>
                {task.title}
              </h3>
              <span className={`text-xs px-2 py-1 rounded-full ${getPriorityColor(task.priority)}`}>
                {task.priority}
              </span>
            </div>
            
            {task.dueDate && (
              <p className="text-sm text-gray-500 mt-1">
                Due: {formatDate(task.dueDate)}
              </p>
            )}
            
            {showDetails && task.description && (
              <p className="text-sm text-gray-600 mt-2">
                {task.description}
              </p>
            )}
            
            {task.tags && task.tags.length > 0 && (
              <div className="flex flex-wrap gap-1 mt-2">
                {task.tags.map((tag, index) => (
                  <span 
                    key={index} 
                    className="inline-block bg-gray-200 rounded-full px-2 py-1 text-xs text-gray-700"
                  >
                    {tag}
                  </span>
                ))}
              </div>
            )}
          </div>
        </div>
        
        <div className="flex space-x-1">
          <Button 
            variant="outline" 
            size="sm" 
            onClick={() => onStartEditing(task)}
          >
            Edit
          </Button>
          <Button 
            variant="outline" 
            size="sm" 
            onClick={() => onDelete(task.id)}
          >
            Delete
          </Button>
          {task.description && (
            <Button 
              variant="outline" 
              size="sm" 
              onClick={() => setShowDetails(!showDetails)}
            >
              {showDetails ? 'Hide' : 'Show'} Details
            </Button>
          )}
        </div>
      </div>
    </div>
  );
}