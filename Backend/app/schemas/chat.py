from pydantic import BaseModel
from typing import Optional

class CreateRoom(BaseModel):
    title: str
    course_id: Optional[int]

class RoomOut(BaseModel):
    id: int
    title: str
    course_id: Optional[int]

class CreateMessage(BaseModel):
    content: str

class MessageOut(BaseModel):
    id: int
    room_id: int
    sender_id: Optional[str]
    content: str
    created_at: str
