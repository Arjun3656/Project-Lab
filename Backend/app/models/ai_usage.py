from sqlmodel import SQLModel, Field
from typing import Optional
from datetime import datetime, date

class AIUsage(SQLModel, table=True):
    id: Optional[str] = Field(default_factory=lambda: __import__('uuid').uuid4().__str__(), primary_key=True)
    user_id: str = Field(index=True)
    api: str
    tokens: int = 0
    period_start: date = Field(default_factory=date.today, index=True)
    created_at: datetime = Field(default_factory=datetime.utcnow)
