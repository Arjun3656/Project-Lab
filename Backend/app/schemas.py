from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime

class UserCreate(BaseModel):
    email: str
    password: str
    display_name: Optional[str] = None
    role: str = "student"

class UserLogin(BaseModel):
    email: str
    password: str

class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"

class CourseCreate(BaseModel):
    title: str
    description: Optional[str] = None
    public: bool = True
    category: Optional[str] = None
    image_url: Optional[str] = None
    price: Optional[float] = 0.0
    duration_hours: Optional[float] = None
    level: Optional[str] = None
    published: bool = False

class CourseRead(BaseModel):
    id: str
    title: str
    description: Optional[str]
    teacher_id: str
    public: bool
    category: Optional[str] = None
    image_url: Optional[str] = None
    price: Optional[float] = 0.0
    rating: Optional[float] = 0.0
    enrollment_count: int = 0
    duration_hours: Optional[float] = None
    level: Optional[str] = None
    published: bool = False

class EnrollmentCreate(BaseModel):
    course_id: str

class EnrollmentRead(BaseModel):
    id: str
    course_id: str
    student_id: str
    enrolled_at: datetime
    progress_percentage: float
    completed: bool

class CourseRatingCreate(BaseModel):
    rating: int = Field(ge=1, le=5)
    review: Optional[str] = None

class LessonCreate(BaseModel):
    course_id: str
    title: str
    description: Optional[str] = None
    content: Optional[str] = None
    video_url: Optional[str] = None
    duration_minutes: Optional[float] = None
    order_index: int = 0
    is_preview: bool = False