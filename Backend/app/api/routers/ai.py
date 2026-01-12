from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel
from app.core.security import get_current_user
from app.db import get_session
from sqlmodel import select
from datetime import date
from sqlmodel import Session
from app.models.ai_usage import AIUsage
from app.services.ai_client import call_groq, call_cohere_summarize, call_cohere_plan
from app.utils.rate_limiter import check_and_increment_usage

router = APIRouter()

class AskIn(BaseModel):
    prompt: str

class SummarizeIn(BaseModel):
    text: str

class PlanIn(BaseModel):
    context: str

DAILY_LIMIT = int(__import__('os').getenv('AI_DAILY_LIMIT', '50'))

@router.post('/ask')
async def ask_ai(payload: AskIn, user=Depends(get_current_user), session=Depends(get_session)):
    uid = getattr(user, 'id', None)
    if not uid:
        raise HTTPException(401, 'Unauthorized')
    # Use rate limiter to check and log usage; for simple per-call cost=1
    allowed = check_and_increment_usage(str(uid), api='assistant', cost=1)
    if not allowed:
        raise HTTPException(429, 'Daily AI limit reached')
    # call Groq for answer (async)
    answer, tokens = await call_groq(payload.prompt)
    # record tokens in ai_usage as well (tokens may be >1)
    usage_row = AIUsage(user_id=str(uid), api='assistant', tokens=tokens)
    with Session(session.bind) as s:
        s.add(usage_row)
        s.commit()
        s.refresh(usage_row)
    return {'answer': answer, 'tokens': tokens}

@router.post('/summarize')
async def summarize(payload: SummarizeIn, user=Depends(get_current_user), session=Depends(get_session)):
    uid = getattr(user, 'id', None)
    if not uid:
        raise HTTPException(401, 'Unauthorized')
    summary = await call_cohere_summarize(payload.text)
    return {'summary': summary}

@router.post('/plan')
async def plan(payload: PlanIn, user=Depends(get_current_user), session=Depends(get_session)):
    uid = getattr(user, 'id', None)
    if not uid:
        raise HTTPException(401, 'Unauthorized')
    plan_text = await call_cohere_plan(payload.context)
    return {'plan': plan_text}
