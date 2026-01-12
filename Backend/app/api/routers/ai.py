from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel
from app.core.security import get_current_user
from app.services.supabase_service import supabase_service
from app.services.ai_client import call_groq, call_cohere_summarize, call_cohere_plan
from app.utils.rate_limiter import check_and_increment_usage

router = APIRouter()

class AskIn(BaseModel):
    prompt: str

class SummarizeIn(BaseModel):
    text: str

class PlanIn(BaseModel):
    context: str

@router.post('/ask')
async def ask_ai(payload: AskIn, user=Depends(get_current_user)):
    uid = getattr(user, 'id', None)
    if not uid:
        raise HTTPException(401, 'Unauthorized')
    
    # Use rate limiter to check and log usage; for simple per-call cost=1
    allowed = check_and_increment_usage(str(uid), api='assistant', cost=1)
    if not allowed:
        raise HTTPException(429, 'Daily AI limit reached')
    
    # call Groq for answer (async)
    answer, tokens = await call_groq(payload.prompt)
    
    # Record usage in Supabase
    try:
        await supabase_service.record_ai_usage(
            user_id=str(uid),
            api='assistant',
            tokens=tokens,
            prompt=payload.prompt,
            response=answer
        )
    except Exception as e:
        # Log error but don't fail the request
        print(f"Failed to record AI usage: {e}")
    
    return {'answer': answer, 'tokens': tokens}

@router.post('/summarize')
async def summarize(payload: SummarizeIn, user=Depends(get_current_user)):
    uid = getattr(user, 'id', None)
    if not uid:
        raise HTTPException(401, 'Unauthorized')
    
    # Use rate limiter to check and log usage
    allowed = check_and_increment_usage(str(uid), api='summarize', cost=1)
    if not allowed:
        raise HTTPException(429, 'Daily AI limit reached')
    
    summary = await call_cohere_summarize(payload.text)
    
    # Record usage in Supabase
    try:
        await supabase_service.record_ai_usage(
            user_id=str(uid),
            api='summarize',
            tokens=len(payload.text.split()),  # Approximate token count
            prompt=payload.text,
            response=summary
        )
    except Exception as e:
        print(f"Failed to record AI usage: {e}")
    
    return {'summary': summary}

@router.post('/plan')
async def plan(payload: PlanIn, user=Depends(get_current_user)):
    uid = getattr(user, 'id', None)
    if not uid:
        raise HTTPException(401, 'Unauthorized')
    
    # Use rate limiter to check and log usage
    allowed = check_and_increment_usage(str(uid), api='plan', cost=1)
    if not allowed:
        raise HTTPException(429, 'Daily AI limit reached')
    
    plan_text = await call_cohere_plan(payload.context)
    
    # Record usage in Supabase
    try:
        await supabase_service.record_ai_usage(
            user_id=str(uid),
            api='plan',
            tokens=len(payload.context.split()),  # Approximate token count
            prompt=payload.context,
            response=plan_text
        )
    except Exception as e:
        print(f"Failed to record AI usage: {e}")
    
    return {'plan': plan_text}
