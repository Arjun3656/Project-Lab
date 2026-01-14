from sqlmodel import SQLModel, Field
from typing import Optional
from pydantic import BaseModel
from datetime import datetime
from sqlalchemy import Column, DateTime

class User(SQLModel, table=True):
    id: Optional[str] = Field(default_factory=lambda: __import__('uuid').uuid4().__str__(), primary_key=True)
    email: str = Field(index=True)
    display_name: Optional[str] = None
    hashed_password: str
    role: str = 'student'
    created_at: datetime = Field(default_factory=datetime.utcnow, sa_column=Column(DateTime))

class UserCreate(BaseModel):
    display_name: str
    email: str
    password: str
    role: str  # student / teacher
