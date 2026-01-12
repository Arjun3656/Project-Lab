from fastapi import APIRouter, Depends, HTTPException
from app.schemas import CourseCreate, CourseRead
from app.core.security import get_current_user
from app.db import get_session
from sqlmodel import select
from app.models import Course

router = APIRouter()

@router.get('/', response_model=list[CourseRead])
async def list_courses(session=Depends(get_session)):
    results = session.exec(select(Course)).all()
    return results

@router.post('/', response_model=CourseRead)
async def create_course(payload: CourseCreate, user=Depends(get_current_user), session=Depends(get_session)):
    if user.role != 'teacher':
        raise HTTPException(403, 'Teacher role required')
    course = Course(title=payload.title, description=payload.description, teacher_id=user.id, public=payload.public)
    session.add(course)
    session.commit()
    session.refresh(course)
    return course
