from fastapi import APIRouter, Depends, HTTPException
from sqlmodel import select
from app.db import get_session, User
from app.schemas import UserCreate, UserLogin, Token
from app.auth import get_password_hash, verify_password, create_access_token
from app.core.security import get_current_user
from app.services.supabase_service import supabase_service
import logging

logger = logging.getLogger(__name__)

router = APIRouter()

@router.post('/signup', response_model=Token)
async def signup(payload: UserCreate, session=Depends(get_session)):
    # check if exists
    existing = session.exec(select(User).where(User.email == payload.email)).first()
    if existing:
        raise HTTPException(400, 'User already exists')
    user = User(id=None, email=payload.email, hashed_password=get_password_hash(payload.password), display_name=payload.display_name, role=payload.role)
    session.add(user)
    try:
        session.commit()
    except Exception as e:
        # rollback and raise a clear HTTP error
        session.rollback()
        raise HTTPException(400, f"Database error: {e}")
    session.refresh(user)
    token = create_access_token({"sub": str(user.id)})
    return {"access_token": token, "token_type": "bearer"}

@router.post('/login', response_model=Token)
async def login(payload: UserLogin, session=Depends(get_session)):
    user = session.exec(select(User).where(User.email == payload.email)).first()
    if not user:
        logger.warning(f"Login failed - user not found: {payload.email}")
        raise HTTPException(401, 'Invalid credentials')
    ok = verify_password(payload.password, user.hashed_password)
    logger.debug(f"Login attempt for {payload.email}: verified={ok}")
    if not ok:
        raise HTTPException(401, 'Invalid credentials')
    token = create_access_token({"sub": str(user.id)})
    return {"access_token": token, "token_type": "bearer"}

@router.get('/me')
async def me(user = Depends(get_current_user)):
    return {"id": user.id, "email": user.email, "display_name": user.display_name, "role": user.role}
