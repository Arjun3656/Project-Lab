from pydantic import BaseModel
from typing import Optional

class CreateRoom(BaseModel):
    title: str
    course_id: Optional[str]

class RoomOut(BaseModel):
    id: str
    title: str
    course_id: Optional[str]

class CreateMessage(BaseModel):
    content: str

class MessageOut(BaseModel):
    id: str
    room_id: str
    sender_id: Optional[str]
    content: str
    created_at: str
