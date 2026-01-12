from sqlmodel import SQLModel, Field
from typing import Optional
from datetime import datetime

class Meeting(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    course_id: Optional[str] = None
    title: str = ''
    jitsi_room: Optional[str] = None
    scheduled_at: Optional[datetime] = None
    created_by: Optional[int] = None
    created_at: datetime = Field(default_factory=datetime.utcnow)
