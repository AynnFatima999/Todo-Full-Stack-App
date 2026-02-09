from fastapi import APIRouter, Depends, HTTPException, status
from sqlmodel import Session
from typing import List, Optional
from src.database.session import get_session
from src.models.todo import TodoCreate, TodoUpdate, TodoRead
from src.services.todo_service import (
    create_todo, get_todos_by_user, get_todo_by_id,
    update_todo, delete_todo, toggle_todo_completion
)
from src.middleware.auth import get_current_user
from src.models.user import UserRead
from src.utils.logging import get_logger

logger = get_logger(__name__)

router = APIRouter()


@router.get("/", response_model=List[TodoRead])
def get_todos(
    completed: Optional[bool] = None,
    current_user: UserRead = Depends(get_current_user),
    session: Session = Depends(get_session)
):
    """
    Get all todos for the current user, optionally filtered by completion status.
    """
    user_id = current_user.id
    return get_todos_by_user(session=session, user_id=user_id, completed=completed)


@router.post("/", response_model=TodoRead)
def create_todo_endpoint(
    todo_create: TodoCreate,
    current_user: UserRead = Depends(get_current_user),
    session: Session = Depends(get_session)
):
    """
    Create a new todo for the current user.
    """
    user_id = current_user.id
    return create_todo(session=session, todo_create=todo_create, user_id=user_id)


@router.get("/{todo_id}", response_model=TodoRead)
def get_todo(
    todo_id: str,
    current_user: UserRead = Depends(get_current_user),
    session: Session = Depends(get_session)
):
    """
    Get a specific todo by ID for the current user.
    """
    user_id = current_user.id
    # This will raise an exception if the todo doesn't exist or doesn't belong to the user
    get_todo_by_id(session=session, todo_id=todo_id, user_id=user_id)

    # Since get_todo_by_id succeeded, we know the todo exists and belongs to the user
    # We can now safely retrieve the full todo details
    todos = get_todos_by_user(session=session, user_id=user_id)
    for todo in todos:
        if todo.id == todo_id:
            return todo

    # This shouldn't happen due to the validation above, but just in case
    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail="Todo not found"
    )


@router.put("/{todo_id}", response_model=TodoRead)
def update_todo_endpoint(
    todo_id: str,
    todo_update: TodoUpdate,
    current_user: UserRead = Depends(get_current_user),
    session: Session = Depends(get_session)
):
    """
    Update a specific todo for the current user.
    """
    user_id = current_user.id
    return update_todo(session=session, todo_id=todo_id, todo_update=todo_update, user_id=user_id)


@router.patch("/{todo_id}/toggle", response_model=TodoRead)
def toggle_todo(
    todo_id: str,
    current_user: UserRead = Depends(get_current_user),
    session: Session = Depends(get_session)
):
    """
    Toggle the completion status of a specific todo for the current user.
    """
    user_id = current_user.id
    return toggle_todo_completion(session=session, todo_id=todo_id, user_id=user_id)


@router.delete("/{todo_id}")
def delete_todo_endpoint(
    todo_id: str,
    current_user: UserRead = Depends(get_current_user),
    session: Session = Depends(get_session)
):
    """
    Delete a specific todo for the current user.
    """
    user_id = current_user.id
    success = delete_todo(session=session, todo_id=todo_id, user_id=user_id)

    if not success:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Todo not found"
        )

    return {"message": "Todo deleted successfully"}