from pydantic import BaseModel
from typing import Optional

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

class CourseRead(BaseModel):
    id: str
    title: str
    description: Optional[str]
    teacher_id: str
    public: bool
