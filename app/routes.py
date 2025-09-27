from fastapi import APIRouter, Depends, HTTPException
from sqlmodel import Session
from .database import get_session
from . import crud, models, schemas

router = APIRouter()

# Users
@router.post("/users")
def add_user(payload: schemas.UserCreate, session: Session = Depends(get_session)):
    u = models.User.from_orm(payload)
    return crud.create_user(session, u)

@router.get("/users")
def get_users(session: Session = Depends(get_session)):
    return crud.list_users(session)

# Projects
@router.post("/projects")
def add_project(payload: schemas.ProjectCreate, session: Session = Depends(get_session)):
    p = models.Project.from_orm(payload)
    return crud.create_project(session, p)

@router.get("/projects")
def get_projects(session: Session = Depends(get_session)):
    return crud.list_projects(session)

# Tasks
@router.post("/tasks")
def add_task(payload: schemas.TaskCreate, session: Session = Depends(get_session)):
    t = models.Task.from_orm(payload)
    return crud.create_task(session, t)

@router.get("/projects/{project_id}/tasks")
def get_tasks(project_id: int, session: Session = Depends(get_session)):
    return crud.list_tasks(session, project_id)

@router.patch("/tasks/{task_id}/status")
def change_task_status(task_id: int, status: str, session: Session = Depends(get_session)):
    updated = crud.update_task_status(session, task_id, status)
    if not updated:
        raise HTTPException(status_code=404, detail="Task not found")
    return updated

# Comments
@router.post("/comments")
def add_comment(payload: schemas.CommentCreate, session: Session = Depends(get_session)):
    c = models.Comment.from_orm(payload)
    return crud.create_comment(session, c)

@router.get("/tasks/{task_id}/comments")
def get_comments(task_id: int, session: Session = Depends(get_session)):
    return crud.list_comments(session, task_id)
