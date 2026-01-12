from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel
from app.core.security import get_current_user
from app.services.supabase_service import supabase_service

router = APIRouter()

class UserUpdate(BaseModel):
    display_name: str | None = None
    avatar_url: str | None = None

@router.patch('/me')
async def update_me(payload: UserUpdate, user=Depends(get_current_user)):
    """Update current user profile"""
    try:
        # Update user profile in Supabase
        updates = {}
        if payload.display_name is not None:
            updates['display_name'] = payload.display_name
        if payload.avatar_url is not None:
            updates['avatar_url'] = payload.avatar_url
        
        if updates:
            await supabase_service.update_user(user.id, updates)
        
        # Return updated user info
        return {
            "id": user.id,
            "email": user.email,
            "display_name": updates.get('display_name', user.display_name),
            "role": user.role,
            "avatar_url": updates.get('avatar_url', getattr(user, 'avatar_url', None))
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to update profile: {str(e)}")

@router.get('/me')
async def get_me(user=Depends(get_current_user)):
    """Get current user profile"""
    try:
        # Get user from Supabase
        user_data = await supabase_service.get_user_by_id(user.id)
        if not user_data:
            raise HTTPException(status_code=404, detail="User not found")
        
        return {
            "id": user_data['id'],
            "email": user_data['email'],
            "display_name": user_data.get('display_name'),
            "role": user_data['role'],
            "avatar_url": user_data.get('avatar_url'),
            "created_at": user_data.get('created_at')
        }
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to fetch profile: {str(e)}")
