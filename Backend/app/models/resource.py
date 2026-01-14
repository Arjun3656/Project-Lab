from sqlmodel import SQLModel, Field
from typing import Optional
from datetime import datetime

class Resource(SQLModel, table=True):
    id: Optional[str] = Field(default_factory=lambda: __import__('uuid').uuid4().__str__(), primary_key=True)
    uploader_id: Optional[str] = Field(default=None, foreign_key='user.id')
    title: str
    resource_type: Optional[str] = None
    description: Optional[str] = None
    visibility: str = 'public'
    content_url: Optional[str] = None
    created_at: datetime = Field(default_factory=datetime.utcnow)
