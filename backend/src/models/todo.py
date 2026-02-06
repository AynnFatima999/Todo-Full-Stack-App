from __future__ import annotations
from sqlmodel import SQLModel, Field, Relationship, Column, DateTime
from datetime import datetime
import uuid
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from .user import User

class TodoBase(SQLModel):
    title: str = Field(max_length=200)
    description: str | None = Field(default=None, max_length=1000)
    is_completed: bool = Field(default=False)
    due_date: datetime | None = Field(default=None)


class Todo(TodoBase, table=True):
    id: str = Field(default_factory=lambda: str(uuid.uuid4()), primary_key=True)
    user_id: str = Field(foreign_key="user.id", index=True)

    created_at: datetime = Field(sa_column=Column(DateTime(timezone=True)), default=datetime.utcnow)
    updated_at: datetime = Field(sa_column=Column(DateTime(timezone=True)), default=datetime.utcnow)

    # Relationship to User - use forward reference string
    user: "User" = Relationship(back_populates="todos")


class TodoCreate(TodoBase):
    pass


class TodoUpdate(SQLModel):
    title: str | None = Field(default=None, max_length=200)
    description: str | None = Field(default=None, max_length=1000)
    is_completed: bool | None = None
    due_date: datetime | None = None


class TodoRead(TodoBase):
    id: str
    user_id: str
    created_at: datetime
    updated_at: datetime