from sqlmodel import SQLModel, Field
from typing import Optional
from datetime import datetime

class Course(SQLModel, table=True):
    id: Optional[str] = Field(default_factory=lambda: __import__('uuid').uuid4().__str__(), primary_key=True)
    teacher_id: Optional[str] = Field(default=None, foreign_key='user.id')
    title: str
    description: Optional[str] = None
    public: bool = True
    published: bool = False
    created_at: datetime = Field(default_factory=datetime.utcnow)
