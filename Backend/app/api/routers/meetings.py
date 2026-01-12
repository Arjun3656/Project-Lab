from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel
from app.core.security import get_current_user
from app.db import get_session
from sqlmodel import select
from app.models import Meeting
import uuid

router = APIRouter()

class MeetingIn(BaseModel):
    course_id: str
    title: str
    scheduled_at: str | None = None

@router.post('/')
async def create_meeting(payload: MeetingIn, user=Depends(get_current_user), session=Depends(get_session)):
    # Only teachers can create meetings for their courses in full app (simplified here)
    room = f"{payload.course_id}-{uuid.uuid4().hex[:6]}"
    join_url = f"https://meet.jit.si/{room}"
    m = Meeting(course_id=payload.course_id, title=payload.title, jitsi_room=room, scheduled_at=payload.scheduled_at, created_by=getattr(user, 'id', None))
    session.add(m)
    session.commit()
    session.refresh(m)
    return {**m.model_dump(), 'join_url': join_url}

@router.get('/')
async def list_meetings(course_id: str | None = None, session=Depends(get_session)):
    q = select(Meeting)
    if course_id:
        q = q.where(Meeting.course_id == course_id)
    return session.exec(q).all()

@router.get('/{meeting_id}')
async def get_meeting(meeting_id: str, session=Depends(get_session)):
    m = session.get(Meeting, meeting_id)
    if not m:
        raise HTTPException(404, 'Not found')
    join_url = f"https://meet.jit.si/{m.jitsi_room}"
    return {**m.model_dump(), 'join_url': join_url}
