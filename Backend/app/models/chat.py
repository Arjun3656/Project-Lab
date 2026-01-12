from sqlmodel import SQLModel, Field
from typing import Optional
from datetime import datetime

class ChatRoom(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    title: str
    course_id: Optional[int] = None
    created_at: datetime = Field(default_factory=datetime.utcnow)

class ChatMessage(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    room_id: int = Field(foreign_key="chatroom.id")
    sender_id: Optional[str] = None
    content: str
    created_at: datetime = Field(default_factory=datetime.utcnow)
