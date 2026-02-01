from sqlalchemy.orm import Session
from . import models, schemas
from .security import get_password_hash, verify_password


def create_user(db: Session, user: schemas.UserCreate):
    hashed_password = get_password_hash(user.password)

    print("HASH LENGTH:", len(hashed_password))
    print("HASH VALUE:", hashed_password)

    new_user = models.User(
        email=user.email,
        password=hashed_password
    )
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user
def get_users(db: Session):
    return db.query(models.User).all()

def get_user_by_id(db: Session, user_id: int):
    return db.query(models.User).filter(models.User.id == user_id).first()


def update_user_email(db: Session, user_id: int, new_email: str):
    user = get_user_by_id(db, user_id)
    if user:
        user.email = new_email
        db.commit()
        db.refresh(user)
    return user


def delete_user(db: Session, user_id: int):
    user = get_user_by_id(db, user_id)
    if user:
        db.delete(user)
        db.commit()
    return user
from .security import verify_password

def authenticate_user(db: Session, email: str, password: str):
    user = db.query(models.User).filter(models.User.email == email).first()
    if not user:
        return None
    if not verify_password(password, user.password):
        return None
    return user

def create_task(db: Session, title: str, description: str, user_id: int):
    task = models.Task(
        title=title,
        description=description,
        owner_id=user_id
    )
    db.add(task)
    db.commit()
    db.refresh(task)
    return task


def get_tasks_by_user(db: Session, user_id: int):
    return db.query(models.Task).filter(models.Task.owner_id == user_id).all()

def update_task(db: Session, task_id: int, title: str, description: str, user_id: int):
    task = db.query(models.Task).filter(
        models.Task.id == task_id,
        models.Task.owner_id == user_id
    ).first()

    if task:
        task.title = title
        task.description = description
        db.commit()
        db.refresh(task)

    return task


def delete_task(db: Session, task_id: int, user_id: int):
    task = db.query(models.Task).filter(
        models.Task.id == task_id,
        models.Task.owner_id == user_id
    ).first()

    if task:
        db.delete(task)
        db.commit()

    return task
