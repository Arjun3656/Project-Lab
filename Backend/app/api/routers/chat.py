from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel
from app.core.security import get_current_user, get_optional_user, require_role
from app.services.supabase_service import supabase_service
from typing import Optional, List

router = APIRouter()

class RoomIn(BaseModel):
    course_id: Optional[str] = None
    title: Optional[str] = None
    is_course_room: bool = True

class MsgIn(BaseModel):
    content: str

@router.post('/')
async def create_room(payload: RoomIn, user=Depends(get_current_user)):
    """Create a new chat room"""
    try:
        # Validate course access if course_id is provided
        if payload.course_id:
            # Check if user has access to the course
            if user.role == 'student':
                # Students need to be enrolled in the course
                # This would need enrollment checking logic
                pass
            elif user.role == 'teacher':
                # Teachers can create rooms for their own courses
                # This would need course ownership checking logic
                pass
        
        room = await supabase_service.create_chat_room(
            title=payload.title or 'New Room',
            course_id=payload.course_id,
            is_course_room=payload.is_course_room
        )
        
        # Return the created room directly (matches SQLModel-based endpoints/tests)
        return room
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to create chat room: {str(e)}")

@router.get('/')
async def list_rooms(
    course_id: Optional[str] = None,
    user=Depends(get_current_user)
):
    """List chat rooms with optional course filtering"""
    try:
        # Filter rooms based on user permissions
        if user.role == 'student':
            # Students only see rooms for courses they're enrolled in
            # This would need enrollment filtering logic
            rooms = await supabase_service.get_chat_rooms(course_id=course_id)
        elif user.role == 'teacher':
            # Teachers see rooms for their own courses
            # This would need course ownership filtering logic
            rooms = await supabase_service.get_chat_rooms(course_id=course_id)
        else:
            # Admins see all rooms
            rooms = await supabase_service.get_chat_rooms(course_id=course_id)
        
        # Return rooms list directly (matches SQLModel-based endpoints/tests)
        return rooms
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to fetch chat rooms: {str(e)}")

@router.get('/{room_id}/messages')
async def get_messages(
    room_id: str,
    limit: int = 100,
    user=Depends(get_optional_user)
):
    """Get messages for a specific chat room"""
    try:
        # Check room access permissions
        rooms = await supabase_service.get_chat_rooms()
        room = next((r for r in rooms if r['id'] == room_id), None)
        
        if not room:
            raise HTTPException(status_code=404, detail="Chat room not found")
        
        # If user is authenticated, check role-based restrictions; unauthenticated users may read messages
        if user:
            if getattr(user, 'role', None) == 'student':
                # Students need to be enrolled in the course
                # This would need enrollment checking logic
                pass
            elif getattr(user, 'role', None) == 'teacher':
                # Teachers can access rooms for their own courses
                # This would need course ownership checking logic
                pass

        messages = await supabase_service.get_messages(room_id=room_id, limit=limit)
        # Return messages list directly (matches SQLModel-based endpoints/tests)
        return messages
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to fetch messages: {str(e)}")

@router.post('/{room_id}/messages')
async def post_message(
    room_id: str,
    payload: MsgIn,
    user=Depends(get_current_user)
):
    """Post a message to a chat room"""
    try:
        # Check room access permissions
        rooms = await supabase_service.get_chat_rooms()
        room = next((r for r in rooms if r['id'] == room_id), None)
        
        if not room:
            raise HTTPException(status_code=404, detail="Chat room not found")
        
        # Check if user has access to post in this room
        if user.role == 'student':
            # Students need to be enrolled in the course
            # This would need enrollment checking logic
            pass
        elif user.role == 'teacher':
            # Teachers can post in rooms for their own courses
            # This would need course ownership checking logic
            pass
        
        message = await supabase_service.post_message(
            room_id=room_id,
            sender_id=user.id,
            content=payload.content
        )
        
        # Return the created message directly
        return message
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to post message: {str(e)}")
