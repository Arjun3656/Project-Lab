from sqlmodel import SQLModel, Field
from typing import Optional
from pydantic import BaseModel
from datetime import datetime

class User(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    email: str = Field(index=True)
    display_name: Optional[str] = None
    hashed_password: str
    role: str = 'student'
    created_at: datetime = Field(default_factory=datetime.utcnow)

class UserCreate(BaseModel):
    display_name: str
    email: str
    password: str
    role: str  # student / teacher
