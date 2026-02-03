"""
Business logic services for the Todo Application
Implements all the core functionality as specified
"""

from sqlmodel import Session, select, and_, or_
from typing import List, Optional
from datetime import datetime
from uuid import UUID
import uuid
from .models import User, Todo, TodoTagLink, TodoStatus, TodoPriority
from .schemas import UserCreate, UserUpdate, TodoCreate, TodoUpdate, TodoComplete


class UserService:
    """
    Service class for user-related operations
    """
    
    @staticmethod
    def create_user(session: Session, user_create: UserCreate) -> User:
        """
        Create a new user
        """
        from .auth import get_password_hash
        
        hashed_password = get_password_hash(user_create.password)
        user = User(
            email=user_create.email,
            name=user_create.name,
            password_hash=hashed_password
        )
        session.add(user)
        session.commit()
        session.refresh(user)
        return user
    
    @staticmethod
    def get_user_by_email(session: Session, email: str) -> Optional[User]:
        """
        Get a user by email
        """
        return session.exec(select(User).where(User.email == email)).first()
    
    @staticmethod
    def get_user_by_id(session: Session, user_id: UUID) -> Optional[User]:
        """
        Get a user by ID
        """
        return session.exec(select(User).where(User.id == user_id)).first()
    
    @staticmethod
    def update_user(session: Session, user_id: UUID, user_update: UserUpdate) -> Optional[User]:
        """
        Update a user's information
        """
        user = session.exec(select(User).where(User.id == user_id)).first()
        if not user:
            return None
        
        # Update fields if provided
        if user_update.name is not None:
            user.name = user_update.name
        if user_update.email is not None:
            user.email = user_update.email
        
        user.updated_at = datetime.utcnow()
        session.add(user)
        session.commit()
        session.refresh(user)
        return user


class TodoService:
    """
    Service class for todo-related operations
    """
    
    @staticmethod
    def create_todo(session: Session, todo_create: TodoCreate, user_id: UUID) -> Todo:
        """
        Create a new todo for a user
        """
        todo = Todo(
            title=todo_create.title,
            description=todo_create.description,
            priority=todo_create.priority,
            due_date=todo_create.due_date,
            user_id=user_id
        )
        
        session.add(todo)
        session.flush()  # Get the ID without committing
        
        # Add tags if provided
        if todo_create.tags:
            for tag_name in todo_create.tags:
                tag_link = TodoTagLink(
                    todo_id=todo.id,
                    tag_name=tag_name
                )
                session.add(tag_link)
        
        session.commit()
        session.refresh(todo)
        return todo
    
    @staticmethod
    def get_todo(session: Session, todo_id: UUID, user_id: UUID) -> Optional[Todo]:
        """
        Get a specific todo for a user
        """
        return session.exec(
            select(Todo).where(
                and_(Todo.id == todo_id, Todo.user_id == user_id)
            )
        ).first()
    
    @staticmethod
    def list_todos(
        session: Session, 
        user_id: UUID, 
        status: Optional[TodoStatus] = None,
        priority: Optional[TodoPriority] = None,
        due_date_from: Optional[datetime] = None,
        due_date_to: Optional[datetime] = None,
        search: Optional[str] = None,
        sort: Optional[str] = None,
        page: int = 1,
        limit: int = 10
    ) -> List[Todo]:
        """
        List todos for a user with optional filters
        """
        statement = select(Todo).where(Todo.user_id == user_id)
        
        # Apply filters
        if status:
            statement = statement.where(Todo.status == status)
        if priority:
            statement = statement.where(Todo.priority == priority)
        if due_date_from:
            statement = statement.where(Todo.due_date >= due_date_from)
        if due_date_to:
            statement = statement.where(Todo.due_date <= due_date_to)
        if search:
            search_lower = f"%{search.lower()}%"
            statement = statement.where(
                or_(
                    Todo.title.ilike(search_lower),
                    Todo.description.ilike(search_lower)
                )
            )
        
        # Apply sorting
        if sort:
            sort_parts = sort.split(':')
            sort_field = sort_parts[0]
            sort_direction = sort_parts[1] if len(sort_parts) > 1 else 'asc'
            
            if sort_field == 'created_at':
                statement = statement.order_by(
                    Todo.created_at.desc() if sort_direction == 'desc' else Todo.created_at.asc()
                )
            elif sort_field == 'updated_at':
                statement = statement.order_by(
                    Todo.updated_at.desc() if sort_direction == 'desc' else Todo.updated_at.asc()
                )
            elif sort_field == 'due_date':
                statement = statement.order_by(
                    Todo.due_date.desc() if sort_direction == 'desc' else Todo.due_date.asc()
                )
            elif sort_field == 'priority':
                statement = statement.order_by(
                    Todo.priority.desc() if sort_direction == 'desc' else Todo.priority.asc()
                )
        else:
            # Default sorting by creation date, newest first
            statement = statement.order_by(Todo.created_at.desc())
        
        # Apply pagination
        offset = (page - 1) * limit
        statement = statement.offset(offset).limit(limit)
        
        return session.exec(statement).all()
    
    @staticmethod
    def update_todo(session: Session, todo_id: UUID, user_id: UUID, todo_update: TodoUpdate) -> Optional[Todo]:
        """
        Update an existing todo
        """
        todo = session.exec(
            select(Todo).where(
                and_(Todo.id == todo_id, Todo.user_id == user_id)
            )
        ).first()
        
        if not todo:
            return None
        
        # Update fields if provided
        if todo_update.title is not None:
            todo.title = todo_update.title
        if todo_update.description is not None:
            todo.description = todo_update.description
        if todo_update.priority is not None:
            todo.priority = todo_update.priority
        if todo_update.due_date is not None:
            todo.due_date = todo_update.due_date
        if todo_update.status is not None:
            todo.status = todo_update.status
            if todo_update.status == TodoStatus.COMPLETED and todo.status != TodoStatus.COMPLETED:
                # Set completed_at when status changes to completed
                todo.completed_at = datetime.utcnow()
        
        todo.updated_at = datetime.utcnow()
        
        # Handle tags separately
        if todo_update.tags is not None:
            # Remove existing tags
            existing_tags = session.exec(
                select(TodoTagLink).where(TodoTagLink.todo_id == todo_id)
            ).all()
            for tag in existing_tags:
                session.delete(tag)
            
            # Add new tags
            for tag_name in todo_update.tags:
                new_tag = TodoTagLink(
                    todo_id=todo.id,
                    tag_name=tag_name
                )
                session.add(new_tag)
        
        session.add(todo)
        session.commit()
        session.refresh(todo)
        return todo
    
    @staticmethod
    def complete_todo(session: Session, todo_id: UUID, user_id: UUID, completed: bool) -> Optional[Todo]:
        """
        Mark a todo as completed or incomplete
        """
        todo = session.exec(
            select(Todo).where(
                and_(Todo.id == todo_id, Todo.user_id == user_id)
            )
        ).first()
        
        if not todo:
            return None
        
        if completed:
            todo.status = TodoStatus.COMPLETED
            if not todo.completed_at:
                todo.completed_at = datetime.utcnow()
        else:
            todo.status = TodoStatus.PENDING
            todo.completed_at = None
        
        todo.updated_at = datetime.utcnow()
        session.add(todo)
        session.commit()
        session.refresh(todo)
        return todo
    
    @staticmethod
    def delete_todo(session: Session, todo_id: UUID, user_id: UUID) -> bool:
        """
        Delete a todo
        """
        todo = session.exec(
            select(Todo).where(
                and_(Todo.id == todo_id, Todo.user_id == user_id)
            )
        ).first()
        
        if not todo:
            return False
        
        session.delete(todo)
        session.commit()
        return True
    
    @staticmethod
    def search_todos(session: Session, user_id: UUID, query: str, limit: int = 20) -> List[Todo]:
        """
        Search todos for a user by keyword
        """
        search_lower = f"%{query.lower()}%"
        statement = select(Todo).where(
            and_(
                Todo.user_id == user_id,
                or_(
                    Todo.title.ilike(search_lower),
                    Todo.description.ilike(search_lower)
                )
            )
        ).limit(limit)
        
        return session.exec(statement).all()