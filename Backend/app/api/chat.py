from fastapi import APIRouter, Depends, HTTPException
from typing import List
from sqlmodel import Session, select
from app.db import get_session, engine
from app.models.chat import ChatRoom, ChatMessage
from app.schemas.chat import CreateRoom, RoomOut, CreateMessage, MessageOut
from app.core.security import get_current_user

router = APIRouter()

@router.get("/", response_model=List[RoomOut])
def list_rooms(course_id: int | None = None):
    with Session(engine) as session:
        stmt = select(ChatRoom)
        if course_id:
            stmt = stmt.where(ChatRoom.course_id == course_id)
        rooms = session.exec(stmt).all()
        return rooms

@router.post("/", response_model=RoomOut)
def create_room(payload: CreateRoom, user=Depends(get_current_user)):
    with Session(engine) as session:
        room = ChatRoom(title=payload.title, course_id=payload.course_id)
        session.add(room)
        session.commit()
        session.refresh(room)
        return room

@router.get("/{room_id}/messages", response_model=List[MessageOut])
def list_messages(room_id: int):
    with Session(engine) as session:
        stmt = select(ChatMessage).where(ChatMessage.room_id == room_id).order_by(ChatMessage.created_at)
        msgs = session.exec(stmt).all()
        return msgs

@router.post("/{room_id}/messages", response_model=MessageOut)
def post_message(room_id: int, payload: CreateMessage, user=Depends(get_current_user)):
    user_id = user.get('sub')
    with Session(engine) as session:
        msg = ChatMessage(room_id=room_id, sender_id=user_id, content=payload.content)
        session.add(msg)
        session.commit()
        session.refresh(msg)
        return msg