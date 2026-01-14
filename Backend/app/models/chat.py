from sqlmodel import SQLModel, Field
from typing import Optional
from datetime import datetime
import uuid

class ChatRoom(SQLModel, table=True):
    id: Optional[str] = Field(default_factory=lambda: str(uuid.uuid4()), primary_key=True)
    title: str
    course_id: Optional[str] = None
    created_at: datetime = Field(default_factory=datetime.utcnow)

class ChatMessage(SQLModel, table=True):
    id: Optional[str] = Field(default_factory=lambda: str(uuid.uuid4()), primary_key=True)
    room_id: Optional[str] = Field(foreign_key="chatroom.id")
    sender_id: Optional[str] = None
    content: str
    created_at: datetime = Field(default_factory=datetime.utcnow)
