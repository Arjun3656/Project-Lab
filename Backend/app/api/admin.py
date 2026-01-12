from fastapi import APIRouter, Depends, HTTPException, Query
from typing import Optional
from datetime import datetime, timedelta
from app.core.security import get_current_user, require_role
from app.services.supabase_service import supabase_service

router = APIRouter()

@router.get('/ai/usage')
async def get_ai_usage(
    user_id: Optional[str] = None, 
    days: int = 1, 
    user=Depends(require_role("admin"))
):
    """Get AI usage statistics (admin only)"""
    try:
        end = datetime.utcnow()
        start = end - timedelta(days=max(1, days))
        
        # Get AI usage from Supabase
        usage_data = await supabase_service.get_ai_usage(
            user_id=user_id,
            start_date=start.isoformat(),
            end_date=end.isoformat()
        )
        
        # Aggregate per user
        totals: dict[str, int] = {}
        for usage in usage_data:
            uid = usage['user_id']
            totals.setdefault(uid, 0)
            totals[uid] += usage['tokens']
        
        return {
            "range": {
                "start": start.isoformat(), 
                "end": end.isoformat()
            }, 
            "totals": totals,
            "usage": usage_data
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to fetch AI usage: {str(e)}")

@router.get('/users')
async def get_all_users(
    user=Depends(require_role("admin"))
):
    """Get all users (admin only)"""
    try:
        users = await supabase_service.get_all_users()
        return {"users": users}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to fetch users: {str(e)}")

@router.get('/stats')
async def get_admin_stats(
    user=Depends(require_role("admin"))
):
    """Get platform statistics (admin only)"""
    try:
        stats = await supabase_service.get_platform_stats()
        return {"stats": stats}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to fetch stats: {str(e)}")
