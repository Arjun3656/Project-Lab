from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel
from app.core.security import get_current_user
from app.db import get_session
from sqlmodel import select
from app.models import AIUsage, AIRequest
from datetime import datetime, date
from sqlmodel import Session
from app.services.ai_client import call_groq, call_cohere_summarize, call_cohere_plan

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
    today = date.today()
    usage = session.exec(select(AIUsage).where(AIUsage.user_id == uid).where(AIUsage.period_start == today)).first()
    if not usage:
        usage = AIUsage(user_id=uid, period_start=today, usage_count=0)
        session.add(usage)
        session.commit()
        session.refresh(usage)
    if usage.usage_count >= DAILY_LIMIT:
        raise HTTPException(429, 'Daily AI limit reached')
    # call Groq for answer
    answer, tokens = await call_groq(payload.prompt)
    # record request
    req = AIRequest(user_id=uid, prompt=payload.prompt, response_meta={'answer': answer}, tokens_used=tokens)
    session.add(req)
    usage.usage_count += 1
    session.add(usage)
    session.commit()
    session.refresh(req)
    return {'answer': answer, 'usage': usage.usage_count}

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
