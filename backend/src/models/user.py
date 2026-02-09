from __future__ import annotations
from sqlmodel import SQLModel, Field, Relationship, Column, DateTime
from datetime import datetime
import uuid
from typing import Optional
from datetime import timezone

class UserBase(SQLModel):
    email: str = Field(unique=True, index=True)
    name: str = Field(max_length=100)
    is_active: bool = Field(default=True)


class User(UserBase, table=True):
    id: str = Field(default_factory=lambda: str(uuid.uuid4()), primary_key=True)
    password_hash: str = Field(max_length=255)  # Explicitly set max length for bcrypt hash
    created_at: datetime = Field(sa_column=Column(DateTime(timezone=True)), default_factory=lambda: datetime.now(timezone.utc))
    updated_at: datetime = Field(sa_column=Column(DateTime(timezone=True)), default_factory=lambda: datetime.now(timezone.utc))

    # Temporarily removing relationship to fix the issue
    # todos: Mapped[List["Todo"]] = Relationship(back_populates="user")


class UserCreate(UserBase):
    password: str


class UserUpdate(SQLModel):
    name: Optional[str] = Field(default=None, max_length=100)
    email: Optional[str] = Field(default=None)
    is_active: Optional[bool] = None


class UserRead(UserBase):
    id: str
    created_at: datetime
    updated_at: datetime