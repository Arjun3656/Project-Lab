from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel
from app.core.security import get_current_user
from app.db import get_session
from sqlmodel import select
from app.models import ChatRoom, Message

router = APIRouter()

class RoomIn(BaseModel):
    course_id: str | None = None
    title: str | None = None

class MsgIn(BaseModel):
    content: str

@router.post('/')
async def create_room(payload: RoomIn, user=Depends(get_current_user), session=Depends(get_session)):
    room = ChatRoom(course_id=payload.course_id, title=payload.title or 'Room')
    session.add(room)
    session.commit()
    session.refresh(room)
    return room

@router.get('/')
async def list_rooms(course_id: str | None = None, session=Depends(get_session)):
    q = select(ChatRoom)
    if course_id:
        q = q.where(ChatRoom.course_id == course_id)
    return session.exec(q).all()

@router.get('/{room_id}/messages')
async def get_messages(room_id: str, session=Depends(get_session)):
    q = select(Message).where(Message.room_id == room_id).order_by(Message.created_at)
    return session.exec(q).all()

@router.post('/{room_id}/messages')
async def post_message(room_id: str, payload: MsgIn, user=Depends(get_current_user), session=Depends(get_session)):
    # simple create message
    m = Message(room_id=room_id, sender_id=getattr(user, 'id', None), content=payload.content)
    session.add(m)
    session.commit()
    session.refresh(m)
    return m
