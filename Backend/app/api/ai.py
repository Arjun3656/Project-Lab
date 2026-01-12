from fastapi import APIRouter, Depends, HTTPException
from app.schemas.ai import AIRequest, AIResponse
from app.services.ai_service import ask_ai
from app.core.security import get_current_user

router = APIRouter()

@router.post("/ask", response_model=AIResponse)
def ask(request: AIRequest, user=Depends(get_current_user)):
    user_id = user.get("sub")
    if not user_id:
        raise HTTPException(status_code=401, detail="Unauthorized")
    res = ask_ai(request.prompt, user_id, model=request.model)
    if "error" in res:
        raise HTTPException(status_code=429, detail=res["error"])
    return {"result": res}

@router.post("/summarize", response_model=AIResponse)
def summarize(request: AIRequest, user=Depends(get_current_user)):
    user_id = user.get("sub")
    res = ask_ai(f"summarize: {request.prompt}", user_id, model=request.model)
    if "error" in res:
        raise HTTPException(status_code=429, detail=res["error"])
    return {"result": res}

@router.post("/plan", response_model=AIResponse)
def plan(request: AIRequest, user=Depends(get_current_user)):
    user_id = user.get("sub")
    res = ask_ai(f"plan: {request.prompt}", user_id, model=request.model)
    if "error" in res:
        raise HTTPException(status_code=429, detail=res["error"])
    return {"result": res}