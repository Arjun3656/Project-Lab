import os
import time
from types import SimpleNamespace
from typing import Optional
import httpx
from jose import jwt
from fastapi import HTTPException, Header, Depends
from app.core.config import settings
from app.db import get_session
from app.models import User
from sqlmodel import select

_jwks = None
_jwks_last_fetch = 0
JWKS_TTL = 60 * 60  # 1 hour cache


async def _fetch_jwks():
    global _jwks, _jwks_last_fetch
    now = time.time()
    if _jwks and (now - _jwks_last_fetch) < JWKS_TTL:
        return _jwks
    if not getattr(settings, 'SUPABASE_URL', None):
        return None
    jwks_url = os.getenv('SUPABASE_JWKS_URL') or f"{settings.SUPABASE_URL}/auth/v1/.well-known/jwks.json"
    async with httpx.AsyncClient() as c:
        r = await c.get(jwks_url, timeout=10.0)
        r.raise_for_status()
        _jwks = r.json()
        _jwks_last_fetch = now
    return _jwks


async def _verify_supabase_token(token: str) -> dict:
    jwks = await _fetch_jwks()
    if not jwks:
        raise HTTPException(status_code=401, detail="JWKS unavailable")
    # get kid from token header
    try:
        header = jwt.get_unverified_header(token)
        kid = header.get('kid')
    except Exception:
        raise HTTPException(status_code=401, detail="Invalid token header")
    key = None
    for k in jwks.get('keys', []):
        if k.get('kid') == kid:
            key = k
            break
    if not key:
        raise HTTPException(status_code=401, detail="JWK key not found")
    try:
        # python-jose supports passing a JWK dict as the key
        payload = jwt.decode(token, key, algorithms=['RS256'], options={"verify_aud": False})
        return payload
    except Exception:
        # try refetch jwks once
        await _fetch_jwks()
        try:
            payload = jwt.decode(token, key, algorithms=['RS256'], options={"verify_aud": False})
            return payload
        except Exception:
            raise HTTPException(status_code=401, detail="Invalid Supabase token")


async def get_current_user(authorization: Optional[str] = Header(None), session=Depends(get_session)):
    """Unified current user dependency. If SUPABASE_JWKS_URL (or SUPABASE_URL) is configured,
    it will verify Supabase JWT and fetch profile from Supabase REST. Otherwise falls back to local JWT.
    Returns either a SimpleNamespace (with id,email,role,display_name) for Supabase mode or a SQLModel User for local mode.
    """
    if not authorization:
        raise HTTPException(status_code=401, detail="Missing authorization")
    token = authorization.split('Bearer ')[-1]

    # If SUPABASE_URL exists, attempt Supabase JWT verification
    if getattr(settings, 'SUPABASE_URL', None):
        try:
            payload = await _verify_supabase_token(token)
            uid = payload.get('sub')
            if not uid:
                raise HTTPException(status_code=401, detail='Invalid token payload')
            # fetch profile via Supabase REST
            url = f"{settings.SUPABASE_URL}/rest/v1/profiles?id=eq.{uid}"
            headers = {"apikey": settings.SUPABASE_KEY, "Authorization": f"Bearer {settings.SUPABASE_KEY}"}
            async with httpx.AsyncClient() as c:
                r = await c.get(url, headers=headers, timeout=10.0)
                r.raise_for_status()
                data = r.json()
            if not data:
                raise HTTPException(status_code=401, detail='Profile not found')
            p = data[0]
            return SimpleNamespace(id=p.get('id'), email=p.get('email'), display_name=p.get('display_name'), role=p.get('role'))
        except HTTPException:
            raise
        except Exception:
            # fallback to local mode below
            pass

    # Fallback: local JWT (created by this app) and local User model
    try:
        from app.auth import SECRET_KEY, ALGORITHM
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        user_id = payload.get('sub')
        if not user_id:
            raise HTTPException(status_code=401, detail='Invalid token payload')
    except Exception as e:
        # Debug: surface decoding issues in server logs for smoke runs
        print('JWT decode error:', repr(e))
        raise HTTPException(status_code=401, detail='Invalid token')

    user = session.exec(select(User).where(User.id == user_id)).first()
    if not user:
        raise HTTPException(status_code=401, detail='User not found')
    return user


async def get_optional_user(authorization: Optional[str] = Header(None), session=Depends(get_session)):
    """Optional user dependency: returns None if no Authorization header is present, otherwise behaves like get_current_user."""
    if not authorization:
        return None
    # Delegate to get_current_user for actual verification; let it raise if token is invalid
    return await get_current_user(authorization=authorization, session=session)


def require_role(role: str):
    async def _dep(user=Depends(get_current_user)):
        user_role = getattr(user, 'role', None)
        if user_role != role:
            raise HTTPException(status_code=403, detail='Insufficient role')
        return user
    return _dep
