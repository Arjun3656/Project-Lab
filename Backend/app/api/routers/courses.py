from fastapi import APIRouter, Depends, HTTPException
from app.core.security import get_current_user, require_role
from app.services.supabase_service import supabase_service
from typing import List, Optional

router = APIRouter(prefix="/courses", tags=["Courses"])

@router.post("/")
async def create_course(
    title: str,
    description: str,
    public: bool = True,
    user=Depends(require_role("teacher"))
):
    """Create a new course"""
    try:
        course = await supabase_service.create_course(
            title=title,
            description=description,
            teacher_id=user.id,
            public=public
        )
        return {
            "message": "Course created successfully",
            "course": course
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to create course: {str(e)}")


@router.get("/")
async def list_courses(
    public_only: bool = True,
    teacher_id: Optional[str] = None,
    user=Depends(get_current_user)
):
    """List courses with optional filtering"""
    try:
        # If user is teacher, they can see their own courses regardless of public status
        if user.role == "teacher":
            courses = await supabase_service.get_courses(
                public_only=False,
                teacher_id=user.id
            )
        else:
            # Students only see public courses
            courses = await supabase_service.get_courses(public_only=True)
        
        return {"courses": courses}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to fetch courses: {str(e)}")


@router.get("/{course_id}")
async def get_course(
    course_id: str,
    user=Depends(get_current_user)
):
    """Get a specific course by ID"""
    try:
        course = await supabase_service.get_course_by_id(course_id)
        if not course:
            raise HTTPException(status_code=404, detail="Course not found")
        
        # Check access permissions
        if not course.get('public') and course.get('teacher_id') != user.id and user.role != "admin":
            raise HTTPException(status_code=403, detail="Access denied")
        
        return {"course": course}
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to fetch course: {str(e)}")
