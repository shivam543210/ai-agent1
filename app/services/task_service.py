# services/task_service.py
"""
Task Service Module

This module contains the business logic for managing tasks.
It provides CRUD operations for tasks including create, read, update, and delete.
"""

from sqlalchemy.orm import Session
from models import Task
from schemas import TaskCreate

def create_task(db: Session, task: TaskCreate, user_id: str):
    """
    Create a new task for a specific user.
    
    Args:
        db (Session): Database session
        task (TaskCreate): Task data to create
        user_id (str): ID of the user creating the task
        
    Returns:
        Task: The created task object with database ID
    """
    db_task = Task(
        user_id=user_id,
        description=task.description,
        scheduled_at=task.scheduled_at,
        priority=task.priority,
        estimated_time=task.estimated_time
    )
    db.add(db_task)
    db.commit()
    db.refresh(db_task)
    return db_task

def get_tasks(db: Session, user_id: str):
    """
    Retrieve all tasks for a specific user.
    
    Args:
        db (Session): Database session
        user_id (str): ID of the user whose tasks to retrieve
        
    Returns:
        list: List of all tasks for the user
    """
    return db.query(Task).filter(Task.user_id == user_id).all()

def get_task(db: Session, user_id: str, task_id: int):
    """
    Retrieve a specific task by ID for a user.
    
    Args:
        db (Session): Database session
        user_id (str): ID of the user
        task_id (int): ID of the task to retrieve
        
    Returns:
        Task: The task object if found, None otherwise
    """
    return db.query(Task).filter(Task.id==task_id, Task.user_id == user_id, ).first()

def delete_task(db: Session, user_id: str, task_id: int):
    """
    Delete a specific task for a user.
    
    Args:
        db (Session): Database session
        user_id (str): ID of the user
        task_id (int): ID of the task to delete
        
    Returns:
        bool: True if task was deleted, False if task not found
    """
    task = db.query(Task).filter(Task.id==task_id, Task.user_id==user_id).first()
    if task:
        db.delete(task)
        db.commit()


