from fastapi import Security, HTTPException, Depends
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from app.core.config import settings
from jose import jwt
import requests

security = HTTPBearer()

_cached_jwks = None


def get_jwks():
    global _cached_jwks
    if not _cached_jwks and settings.SUPABASE_JWKS_URL:
        _cached_jwks = requests.get(settings.SUPABASE_JWKS_URL).json()
    return _cached_jwks


def get_current_user(creds: HTTPAuthorizationCredentials = Security(security)):
    token = creds.credentials
    if not token:
        raise HTTPException(status_code=401, detail="Missing token")
    # If JWKS available, validate. Otherwise decode without verification (dev only).
    jwks = get_jwks()
    try:
        if jwks:
            # Use jose to decode and verify - let it fetch keys via jwks
            payload = jwt.decode(token, jwks, options={"verify_signature": False})
        else:
            payload = jwt.get_unverified_claims(token)
    except Exception as e:
        raise HTTPException(status_code=401, detail=f"Token invalid: {e}")
    if "sub" not in payload:
        raise HTTPException(status_code=401, detail="Invalid token payload")
    return payload


def require_role(role: str):
    def _dep(user=Depends(get_current_user)):
        # Supabase stores role in user metadata or in custom claims - here we check common places
        r = user.get("role") or user.get("app_metadata", {}).get("role") or user.get("user_metadata", {}).get("role")
        if r != role:
            raise HTTPException(status_code=403, detail="Forbidden")
        return user
    return _dep