from sqlmodel import Session, select
from typing import Optional
from src.models.user import User, UserCreate, UserRead
from src.utils.auth import get_password_hash, verify_password
from fastapi import HTTPException, status

def create_user(*, session: Session, user_create: UserCreate) -> UserRead:
    """
    Create a new user in the database.
    """
    # Check if user with this email already exists
    existing_user = session.exec(select(User).where(User.email == user_create.email)).first()
    if existing_user:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="A user with this email already exists"
        )

    # Hash the password using bcrypt
    hashed_password = get_password_hash(user_create.password)
    db_user = User(
        email=user_create.email,
        name=user_create.name,
        password_hash=hashed_password
    )

    session.add(db_user)
    session.commit()
    session.refresh(db_user)

    return UserRead(
        id=db_user.id,
        email=db_user.email,
        name=db_user.name,
        is_active=db_user.is_active,
        created_at=db_user.created_at,
        updated_at=db_user.updated_at
    )


def authenticate_user(*, session: Session, email: str, password: str) -> Optional[User]:
    """
    Authenticate a user by email and password.
    """
    user = session.exec(select(User).where(User.email == email)).first()
    if not user:
        return None

    if not verify_password(password, user.password_hash):
        return None

    return user