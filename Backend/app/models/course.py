from sqlmodel import SQLModel, Field
from typing import Optional
from datetime import datetime

class Course(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    teacher_id: Optional[int] = Field(default=None, foreign_key='user.id')
    title: str
    description: Optional[str] = None
    published: bool = False
    created_at: datetime = Field(default_factory=datetime.utcnow)
