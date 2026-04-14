# services/task_service.py
from sqlalchemy.orm import Session
from models import Task
from schemas import TaskCreate

def create_task(db: Session, task: TaskCreate, user_id: str):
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

def get_tasks(db:session , user_id : str):
    return db.query(Task).filter(Task.user_id == user_id).all()

def get_task(db;session, user_id : str, task_id : int):
    return db.query(Task).filter(Task.id==task_id, Task.user_id == user_id, ).first()

def delete_task(db:session, user_id : str, task_id : int):
    task = db.query(Task).filter(Task.id==task_id, Task.user_id==user_id).first()
    if task:
        db.delete(task)
        db.commit()
        

