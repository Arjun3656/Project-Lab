from datetime import datetime, timedelta
from sqlmodel import Session, select
from app.models.ai_usage import AIUsage
from app.db import engine
from app.core.config import settings


def check_and_increment_usage(user_id: str, api: str, cost: int = 1) -> bool:
    """Check daily usage and insert a row if allowed. Synchronous with SQLModel Session."""
    with Session(engine) as session:
        start_of_day = datetime.utcnow().replace(hour=0, minute=0, second=0, microsecond=0)
        stmt = select(AIUsage).where(AIUsage.user_id == user_id, AIUsage.api == api, AIUsage.created_at >= start_of_day)
        rows = session.exec(stmt).all()
        total = sum(r.tokens for r in rows) if rows else 0
        if total + cost > settings.AI_DAILY_REQUEST_LIMIT:
            return False
        usage = AIUsage(user_id=user_id, api=api, tokens=cost)
        session.add(usage)
        session.commit()
        return True
