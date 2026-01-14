from sqlmodel import SQLModel, Field
from typing import Optional
from datetime import datetime

class Meeting(SQLModel, table=True):
    id: Optional[str] = Field(default_factory=lambda: __import__('uuid').uuid4().__str__(), primary_key=True)
    course_id: Optional[str] = None
    title: str = ''
    jitsi_room: Optional[str] = None
    scheduled_at: Optional[datetime] = None
    created_by: Optional[str] = None
    created_at: datetime = Field(default_factory=datetime.utcnow)
