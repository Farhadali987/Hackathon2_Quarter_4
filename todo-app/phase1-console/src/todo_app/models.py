"""
Models module for the Todo Console Application.

This module defines the data structures used in the application,
specifically the Task dataclass.
"""
from dataclasses import dataclass
from typing import Optional


@dataclass
class Task:
    """
    Represents a task in the todo application.
    
    Attributes:
        id (int): Unique identifier for the task
        title (str): Title of the task (required)
        description (str): Description of the task (optional)
        completed (bool): Status of the task (True = completed, False = pending)
    """
    id: int
    title: str
    description: str = ""
    completed: bool = False