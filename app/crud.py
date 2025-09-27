from sqlmodel import Session, select
from . import models

# Users
def create_user(session: Session, user: models.User):
    session.add(user)
    session.commit()
    session.refresh(user)
    return user

def list_users(session: Session):
    return session.exec(select(models.User)).all()

# Projects
def create_project(session: Session, project: models.Project):
    session.add(project)
    session.commit()
    session.refresh(project)
    return project

def list_projects(session: Session):
    return session.exec(select(models.Project)).all()

# Tasks
def create_task(session: Session, task: models.Task):
    session.add(task)
    session.commit()
    session.refresh(task)
    return task

def list_tasks(session: Session, project_id: int):
    return session.exec(select(models.Task).where(models.Task.project_id == project_id)).all()

def update_task_status(session: Session, task_id: int, status: str):
    task = session.get(models.Task, task_id)
    if task:
        task.status = status
        session.add(task)
        session.commit()
        session.refresh(task)
    return task

# Comments
def create_comment(session: Session, comment: models.Comment):
    session.add(comment)
    session.commit()
    session.refresh(comment)
    return comment

def list_comments(session: Session, task_id: int):
    return session.exec(select(models.Comment).where(models.Comment.task_id == task_id)).all()
