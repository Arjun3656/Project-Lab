from pydantic import BaseModel
from typing import Optional

class AIRequest(BaseModel):
    prompt: str
    model: Optional[str] = "cohere"

class AIResponse(BaseModel):
    result: dict | str
