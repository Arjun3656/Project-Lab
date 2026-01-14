from sqlmodel import SQLModel, Field
from typing import Optional, Dict, Any
from datetime import datetime, date
from sqlalchemy import Column, JSON, DateTime
import uuid

# Use extend_existing=True in __table_args__ to allow tables to be redefined
# if they already exist. This prevents errors when models are imported from
# both models.py and models/ package.

class User(SQLModel, table=True):
    __table_args__ = {'extend_existing': True}
    
    id: Optional[str] = Field(default_factory=lambda: str(uuid.uuid4()), primary_key=True)
    email: str
    hashed_password: str
    display_name: Optional[str] = None
    role: str = "student"
    created_at: datetime = Field(default_factory=datetime.utcnow, sa_column=Column(DateTime))

class Course(SQLModel, table=True):
    __table_args__ = {'extend_existing': True}
    
    id: Optional[str] = Field(default_factory=lambda: str(uuid.uuid4()), primary_key=True)
    title: str
    description: Optional[str] = None
    teacher_id: str
    public: bool = True
    category: Optional[str] = None
    image_url: Optional[str] = None
    price: Optional[float] = 0.0
    rating: Optional[float] = 0.0
    enrollment_count: int = 0
    duration_hours: Optional[float] = None
    level: Optional[str] = None  # Beginner, Intermediate, Advanced
    published: bool = False
    created_at: datetime = Field(default_factory=datetime.utcnow, sa_column=Column(DateTime))
    updated_at: datetime = Field(default_factory=datetime.utcnow, sa_column=Column(DateTime))

class Resource(SQLModel, table=True):
    __table_args__ = {'extend_existing': True}
    
    id: Optional[str] = Field(default_factory=lambda: str(uuid.uuid4()), primary_key=True)
    title: str
    description: Optional[str] = None
    storage_path: Optional[str] = None
    resource_type: Optional[str] = None
    visibility: str = "public"
    uploaded_by: Optional[str] = None
    created_at: datetime = Field(default_factory=datetime.utcnow, sa_column=Column(DateTime))

class AIUsage(SQLModel, table=True):
    __table_args__ = {'extend_existing': True}
    
    id: Optional[str] = Field(default_factory=lambda: str(uuid.uuid4()), primary_key=True)
    user_id: Optional[str] = None
    api: Optional[str] = None
    tokens: int = 0
    period_start: Optional[date] = Field(default_factory=lambda: datetime.utcnow().date())
    created_at: datetime = Field(default_factory=datetime.utcnow, sa_column=Column(DateTime))

class AIRequest(SQLModel, table=True):
    __table_args__ = {'extend_existing': True}
    
    id: Optional[str] = Field(default_factory=lambda: str(uuid.uuid4()), primary_key=True)
    user_id: Optional[str] = None
    prompt: Optional[str] = None
    response_meta: Optional[Dict[str, Any]] = Field(default=None, sa_column=Column(JSON))
    tokens_used: Optional[int] = 0
    cost_estimate: Optional[float] = 0.0
    created_at: datetime = Field(default_factory=datetime.utcnow, sa_column=Column(DateTime))

class ChatRoom(SQLModel, table=True):
    __table_args__ = {'extend_existing': True}
    
    id: Optional[str] = Field(default_factory=lambda: str(uuid.uuid4()), primary_key=True)
    course_id: Optional[str] = None
    title: Optional[str] = None
    is_course_room: bool = True
    created_at: datetime = Field(default_factory=datetime.utcnow, sa_column=Column(DateTime))

class Message(SQLModel, table=True):
    __table_args__ = {'extend_existing': True}
    
    id: Optional[str] = Field(default_factory=lambda: str(uuid.uuid4()), primary_key=True)
    room_id: Optional[str] = None
    sender_id: Optional[str] = None
    content: Optional[str] = None
    meta: Optional[Dict[str, Any]] = Field(default=None, sa_column=Column(JSON))
    created_at: datetime = Field(default_factory=datetime.utcnow, sa_column=Column(DateTime))

class Meeting(SQLModel, table=True):
    __table_args__ = {'extend_existing': True}
    
    id: Optional[str] = Field(default_factory=lambda: str(uuid.uuid4()), primary_key=True)
    course_id: Optional[str] = None
    title: Optional[str] = None
    jitsi_room: Optional[str] = None
    scheduled_at: Optional[datetime] = None
    created_by: Optional[str] = None
    created_at: datetime = Field(default_factory=datetime.utcnow, sa_column=Column(DateTime))

class Enrollment(SQLModel, table=True):
    __table_args__ = {'extend_existing': True}
    
    id: Optional[str] = Field(default_factory=lambda: str(uuid.uuid4()), primary_key=True)
    course_id: str
    student_id: str
    enrolled_at: datetime = Field(default_factory=datetime.utcnow, sa_column=Column(DateTime))
    progress_percentage: float = 0.0
    completed: bool = False
    completed_at: Optional[datetime] = Field(default=None, sa_column=Column(DateTime))

class CourseProgress(SQLModel, table=True):
    __table_args__ = {'extend_existing': True}
    
    id: Optional[str] = Field(default_factory=lambda: str(uuid.uuid4()), primary_key=True)
    enrollment_id: str
    lesson_id: Optional[str] = None
    completed: bool = False
    last_accessed_at: datetime = Field(default_factory=datetime.utcnow, sa_column=Column(DateTime))
    time_spent_minutes: float = 0.0

class CourseRating(SQLModel, table=True):
    __table_args__ = {'extend_existing': True}
    
    id: Optional[str] = Field(default_factory=lambda: str(uuid.uuid4()), primary_key=True)
    course_id: str
    user_id: str
    rating: int = Field(ge=1, le=5)  # 1-5 stars
    review: Optional[str] = None
    created_at: datetime = Field(default_factory=datetime.utcnow, sa_column=Column(DateTime))

class Lesson(SQLModel, table=True):
    __table_args__ = {'extend_existing': True}
    
    id: Optional[str] = Field(default_factory=lambda: str(uuid.uuid4()), primary_key=True)
    course_id: str
    title: str
    description: Optional[str] = None
    content: Optional[str] = None
    video_url: Optional[str] = None
    duration_minutes: Optional[float] = None
    order_index: int = 0
    is_preview: bool = False
    created_at: datetime = Field(default_factory=datetime.utcnow, sa_column=Column(DateTime))
