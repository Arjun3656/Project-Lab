from fastapi import APIRouter, Depends
from app.core.security import require_role

router = APIRouter(prefix="/courses", tags=["Courses"])

@router.post("/")
def create_course(
    title: str,
    description: str,
    user=Depends(require_role("teacher"))
):
    return {
        "message": "Course created",
        "teacher_id": user.id
    }


@router.get("/")
def list_courses():
    return {"courses": []}
