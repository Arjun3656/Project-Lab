from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel
from app.core.security import get_current_user
from app.db import get_session
from app.models import User
from sqlmodel import select

router = APIRouter()

class UserUpdate(BaseModel):
    display_name: str | None = None
    avatar_url: str | None = None

@router.patch('/me')
async def update_me(payload: UserUpdate, user=Depends(get_current_user), session=Depends(get_session)):
    # user can be SimpleNamespace (supabase) or local User model
    if hasattr(user, 'id') and isinstance(user.id, str):
        # local User model
        u = session.get(User, user.id)
        if not u:
            raise HTTPException(404, 'User not found')
        if payload.display_name is not None:
            u.display_name = payload.display_name
        session.add(u)
        session.commit()
        session.refresh(u)
        return {"id": u.id, "email": u.email, "display_name": u.display_name, "role": u.role}
    else:
        # Supabase profile: proxy the update via REST
        from app.core.config import settings
        import httpx
        url = f"{settings.SUPABASE_URL}/rest/v1/profiles?id=eq.{user.id}"
        headers = {"apikey": settings.SUPABASE_KEY, "Authorization": f"Bearer {settings.SUPABASE_KEY}", "Content-Type": "application/json"}
        body = {}
        if payload.display_name is not None:
            body['display_name'] = payload.display_name
        if payload.avatar_url is not None:
            body['avatar_url'] = payload.avatar_url
        async with httpx.AsyncClient() as c:
            r = await c.patch(url, headers=headers, json=body, timeout=10.0)
            r.raise_for_status()
        return body
