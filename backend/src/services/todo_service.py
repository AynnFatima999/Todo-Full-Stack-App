from sqlmodel import Session, select
from typing import List, Optional
from src.models.todo import Todo, TodoCreate, TodoUpdate, TodoRead
from src.models.user import User
from fastapi import HTTPException, status

def create_todo(*, session: Session, todo_create: TodoCreate, user_id: str) -> TodoRead:
    """
    Create a new todo item for a user.
    """
    db_todo = Todo(**todo_create.model_dump(), user_id=user_id)
    session.add(db_todo)
    session.commit()
    session.refresh(db_todo)

    return TodoRead(
        id=db_todo.id,
        title=db_todo.title,
        description=db_todo.description,
        is_completed=db_todo.is_completed,
        user_id=db_todo.user_id,
        due_date=db_todo.due_date,
        created_at=db_todo.created_at,
        updated_at=db_todo.updated_at
    )


def get_todos_by_user(*, session: Session, user_id: str, completed: Optional[bool] = None) -> List[TodoRead]:
    """
    Get all todos for a specific user, optionally filtered by completion status.
    """
    query = select(Todo).where(Todo.user_id == user_id)

    if completed is not None:
        query = query.where(Todo.is_completed == completed)

    todos = session.exec(query).all()

    return [
        TodoRead(
            id=todo.id,
            title=todo.title,
            description=todo.description,
            is_completed=todo.is_completed,
            user_id=todo.user_id,
            due_date=todo.due_date,
            created_at=todo.created_at,
            updated_at=todo.updated_at
        )
        for todo in todos
    ]


def get_todo_by_id(*, session: Session, todo_id: str, user_id: str) -> Todo:
    """
    Get a specific todo by ID for a specific user.
    """
    todo = session.exec(
        select(Todo).where(Todo.id == todo_id, Todo.user_id == user_id)
    ).first()

    if not todo:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Todo not found"
        )

    return todo


def update_todo(*, session: Session, todo_id: str, todo_update: TodoUpdate, user_id: str) -> TodoRead:
    """
    Update a specific todo for a user.
    """
    db_todo = get_todo_by_id(session=session, todo_id=todo_id, user_id=user_id)

    update_data = todo_update.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(db_todo, field, value)

    db_todo.updated_at = db_todo.__dict__['updated_at']  # Update timestamp

    session.add(db_todo)
    session.commit()
    session.refresh(db_todo)

    return TodoRead(
        id=db_todo.id,
        title=db_todo.title,
        description=db_todo.description,
        is_completed=db_todo.is_completed,
        user_id=db_todo.user_id,
        due_date=db_todo.due_date,
        created_at=db_todo.created_at,
        updated_at=db_todo.updated_at
    )


def delete_todo(*, session: Session, todo_id: str, user_id: str) -> bool:
    """
    Delete a specific todo for a user.
    """
    db_todo = get_todo_by_id(session=session, todo_id=todo_id, user_id=user_id)

    session.delete(db_todo)
    session.commit()

    return True


def toggle_todo_completion(*, session: Session, todo_id: str, user_id: str) -> TodoRead:
    """
    Toggle the completion status of a specific todo for a user.
    """
    db_todo = get_todo_by_id(session=session, todo_id=todo_id, user_id=user_id)

    db_todo.is_completed = not db_todo.is_completed
    db_todo.updated_at = db_todo.__dict__['updated_at']  # Update timestamp

    session.add(db_todo)
    session.commit()
    session.refresh(db_todo)

    return TodoRead(
        id=db_todo.id,
        title=db_todo.title,
        description=db_todo.description,
        is_completed=db_todo.is_completed,
        user_id=db_todo.user_id,
        due_date=db_todo.due_date,
        created_at=db_todo.created_at,
        updated_at=db_todo.updated_at
    )