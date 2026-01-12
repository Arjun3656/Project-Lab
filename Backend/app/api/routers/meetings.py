from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel
from app.core.security import get_current_user, require_role
from app.services.supabase_service import supabase_service
from typing import Optional

router = APIRouter()

class MeetingIn(BaseModel):
    course_id: str
    title: str
    scheduled_at: Optional[str] = None

@router.post('/')
async def create_meeting(
    payload: MeetingIn, 
    user=Depends(require_role("teacher"))
):
    """Create a new meeting (teachers only)"""
    try:
        # Verify teacher owns the course
        courses = await supabase_service.get_courses(teacher_id=user.id)
        course = next((c for c in courses if c['id'] == payload.course_id), None)
        
        if not course:
            raise HTTPException(status_code=403, detail="You can only create meetings for your own courses")
        
        meeting = await supabase_service.create_meeting(
            course_id=payload.course_id,
            title=payload.title,
            created_by=user.id,
            scheduled_at=payload.scheduled_at
        )
        
        join_url = f"https://meet.jit.si/{meeting['jitsi_room']}"
        
        return {
            "message": "Meeting created successfully",
            "meeting": meeting,
            "join_url": join_url
        }
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to create meeting: {str(e)}")

@router.get('/')
async def list_meetings(
    course_id: Optional[str] = None,
    user=Depends(get_current_user)
):
    """List meetings with optional course filtering"""
    try:
        # Filter meetings based on user permissions
        if user.role == 'student':
            # Students only see meetings for courses they're enrolled in
            # This would need enrollment filtering logic
            meetings = await supabase_service.get_meetings(course_id=course_id)
        elif user.role == 'teacher':
            # Teachers see meetings for their own courses
            if course_id:
                # Verify teacher owns the course
                courses = await supabase_service.get_courses(teacher_id=user.id)
                course = next((c for c in courses if c['id'] == course_id), None)
                if not course:
                    raise HTTPException(status_code=403, detail="Access denied to course meetings")
            
            meetings = await supabase_service.get_meetings(course_id=course_id)
        else:
            # Admins see all meetings
            meetings = await supabase_service.get_meetings(course_id=course_id)
        
        # Add join URLs
        for meeting in meetings:
            meeting['join_url'] = f"https://meet.jit.si/{meeting['jitsi_room']}"
        
        return {"meetings": meetings}
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to fetch meetings: {str(e)}")

@router.get('/{meeting_id}')
async def get_meeting(
    meeting_id: str, 
    user=Depends(get_current_user)
):
    """Get a specific meeting by ID"""
    try:
        # This would need to be implemented in supabase_service
        # For now, get from list and filter
        meetings = await supabase_service.get_meetings()
        meeting = next((m for m in meetings if m['id'] == meeting_id), None)
        
        if not meeting:
            raise HTTPException(status_code=404, detail="Meeting not found")
        
        # Check access permissions
        if user.role == 'student':
            # Students need to be enrolled in the course
            # This would need enrollment checking logic
            pass
        elif user.role == 'teacher':
            # Teachers can access meetings for their own courses
            # This would need course ownership checking logic
            pass
        
        join_url = f"https://meet.jit.si/{meeting['jitsi_room']}"
        
        return {
            "meeting": meeting,
            "join_url": join_url
        }
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to fetch meeting: {str(e)}")
