from sqlmodel import SQLModel, Field
from typing import Optional
from datetime import datetime

class AIUsage(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    user_id: str = Field(index=True)
    api: str
    tokens: int = 0
    created_at: datetime = Field(default_factory=datetime.utcnow)
