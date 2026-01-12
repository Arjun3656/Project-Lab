from sqlmodel import SQLModel, Field
from typing import Optional, Dict, Any
from datetime import datetime, date
from sqlalchemy import Column, JSON
import uuid

class User(SQLModel, table=True):
    id: Optional[str] = Field(default_factory=lambda: str(uuid.uuid4()), primary_key=True)
    email: str
    hashed_password: str
    display_name: Optional[str] = None
    role: str = "student"
    created_at: datetime = Field(default_factory=datetime.utcnow)

class Course(SQLModel, table=True):
    id: Optional[str] = Field(default_factory=lambda: str(uuid.uuid4()), primary_key=True)
    title: str
    description: Optional[str] = None
    teacher_id: str
    public: bool = True
    created_at: datetime = Field(default_factory=datetime.utcnow)

class Resource(SQLModel, table=True):
    id: Optional[str] = Field(default_factory=lambda: str(uuid.uuid4()), primary_key=True)
    title: str
    description: Optional[str] = None
    storage_path: Optional[str] = None
    resource_type: Optional[str] = None
    visibility: str = "public"
    uploaded_by: Optional[str] = None
    created_at: datetime = Field(default_factory=datetime.utcnow)

class AIUsage(SQLModel, table=True):
    id: Optional[str] = Field(default_factory=lambda: str(uuid.uuid4()), primary_key=True)
    user_id: Optional[str] = None
    period_start: Optional[date] = Field(default_factory=lambda: datetime.utcnow().date())
    usage_count: int = 0

class AIRequest(SQLModel, table=True):
    id: Optional[str] = Field(default_factory=lambda: str(uuid.uuid4()), primary_key=True)
    user_id: Optional[str] = None
    prompt: Optional[str] = None
    response_meta: Optional[Dict[str, Any]] = Field(default=None, sa_column=Column(JSON))
    tokens_used: Optional[int] = 0
    cost_estimate: Optional[float] = 0.0
    created_at: datetime = Field(default_factory=datetime.utcnow)

class ChatRoom(SQLModel, table=True):
    id: Optional[str] = Field(default_factory=lambda: str(uuid.uuid4()), primary_key=True)
    course_id: Optional[str] = None
    title: Optional[str] = None
    is_course_room: bool = True
    created_at: datetime = Field(default_factory=datetime.utcnow)

class Message(SQLModel, table=True):
    id: Optional[str] = Field(default_factory=lambda: str(uuid.uuid4()), primary_key=True)
    room_id: Optional[str] = None
    sender_id: Optional[str] = None
    content: Optional[str] = None
    meta: Optional[Dict[str, Any]] = Field(default=None, sa_column=Column(JSON))
    created_at: datetime = Field(default_factory=datetime.utcnow)

class Meeting(SQLModel, table=True):
    id: Optional[str] = Field(default_factory=lambda: str(uuid.uuid4()), primary_key=True)
    course_id: Optional[str] = None
    title: Optional[str] = None
    jitsi_room: Optional[str] = None
    scheduled_at: Optional[datetime] = None
    created_by: Optional[str] = None
    created_at: datetime = Field(default_factory=datetime.utcnow)
