from __future__ import annotations
from sqlmodel import SQLModel, Field, Column, DateTime
from datetime import datetime
import uuid
from datetime import timezone

class TodoBase(SQLModel):
    title: str = Field(max_length=200)
    description: str | None = Field(default=None, max_length=1000)
    is_completed: bool = Field(default=False)
    due_date: datetime | None = Field(default=None)


class Todo(TodoBase, table=True):
    id: str = Field(default_factory=lambda: str(uuid.uuid4()), primary_key=True)
    user_id: str = Field(foreign_key="user.id", index=True)  # Reference to the User table (SQLModel uses table name)

    created_at: datetime = Field(sa_column=Column(DateTime(timezone=True)), default_factory=lambda: datetime.now(timezone.utc))
    updated_at: datetime = Field(sa_column=Column(DateTime(timezone=True)), default_factory=lambda: datetime.now(timezone.utc))

    # Temporarily removing relationship to fix the issue
    # user: Mapped["User"] = Relationship(back_populates="todos")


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