from fastapi import APIRouter, Depends, HTTPException, Query
from sqlmodel import Session, select
from typing import Optional
from datetime import datetime, timedelta
from app.core.security import get_current_user, require_role
from app.models.ai_usage import AIUsage
from app.db import engine

router = APIRouter()

@router.get('/ai/usage')
def get_ai_usage(user_id: Optional[str] = None, days: int = 1, user=Depends(get_current_user)):
    # Require admin role
    if getattr(user, 'role', None) != 'admin':
        raise HTTPException(status_code=403, detail='Forbidden')
    end = datetime.utcnow()
    start = end - timedelta(days=max(1, days))
    with Session(engine) as session:
        stmt = select(AIUsage)
        if user_id:
            stmt = stmt.where(AIUsage.user_id == user_id)
        stmt = stmt.where(AIUsage.created_at >= start, AIUsage.created_at <= end)
        rows = session.exec(stmt).all()
        # Aggregate per user
        totals: dict[str, int] = {}
        for r in rows:
            totals.setdefault(r.user_id, 0)
            totals[r.user_id] += r.tokens
        return {"range": {"start": start.isoformat(), "end": end.isoformat()}, "totals": totals}
