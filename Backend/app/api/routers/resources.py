from fastapi import APIRouter, Depends, HTTPException, UploadFile, File
from app.core.security import get_current_user, get_optional_user
from app.services.supabase_service import supabase_service
from pydantic import BaseModel
from typing import Optional

router = APIRouter()

class ResourceIn(BaseModel):
    title: str
    description: Optional[str] = None
    resource_type: Optional[str] = None
    visibility: str = 'public'
    course_id: Optional[str] = None

@router.get('/')
async def list_resources(
    visibility: str = 'public',
    course_id: Optional[str] = None,
    user=Depends(get_optional_user)
):
    """List resources with optional filtering"""
    try:
        # Filter by user permissions
        uploaded_by = user.id if (user and visibility == 'private') else None
        resources = await supabase_service.get_resources(
            visibility=visibility,
            uploaded_by=uploaded_by
        )
        # Return a list directly (tests expect a plain list)
        return resources
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to fetch resources: {str(e)}")

@router.post('/', status_code=201)
async def create_resource(payload: ResourceIn, user=Depends(get_current_user)):
    """Create a new resource with Supabase storage integration"""
    try:
        # Generate signed upload URL for Supabase storage
        storage_path = f"resources/{user.id}/{payload.title.replace(' ', '_')}"
        
        resource = await supabase_service.create_resource(
            title=payload.title,
            description=payload.description,
            resource_type=payload.resource_type,
            visibility=payload.visibility,
            uploaded_by=user.id,
            storage_path=storage_path
        )
        
        upload_url = f"supabase://{storage_path}"
        return {
            "upload": {"url": upload_url, "resource_id": resource.get('id')},
            "title": resource.get('title'),
            "resource": resource,
            "message": "Resource created. Upload file directly to Supabase storage."
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to create resource: {str(e)}")

@router.get('/{resource_id}')
async def get_resource(resource_id: str, user=Depends(get_current_user)):
    """Get a specific resource by ID"""
    try:
        # This would need to be implemented in supabase_service
        # For now, return a placeholder
        resources = await supabase_service.get_resources()
        resource = next((r for r in resources if r['id'] == resource_id), None)
        
        if not resource:
            raise HTTPException(status_code=404, detail='Resource not found')
        
        # Check access permissions
        if (resource.get('visibility') == 'private' and 
            resource.get('uploaded_by') != user.id and 
            user.role != 'admin'):
            raise HTTPException(status_code=403, detail='Access denied')
        
        return {"resource": resource}
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to fetch resource: {str(e)}")

# Supabase storage upload endpoint
@router.post('/{resource_id}/upload-url')
async def get_upload_url(resource_id: str, user=Depends(get_current_user)):
    """Get signed upload URL for Supabase storage"""
    try:
        # Verify resource ownership
        resources = await supabase_service.get_resources(uploaded_by=user.id)
        resource = next((r for r in resources if r['id'] == resource_id), None)
        
        if not resource:
            raise HTTPException(status_code=404, detail='Resource not found')
        
        # Generate signed upload URL (this would integrate with Supabase storage)
        upload_url = f"supabase://{resource.get('storage_path', '')}"
        
        return {
            "upload_url": upload_url,
            "resource_id": resource_id,
            "message": "Upload file directly to Supabase storage using this URL"
        }
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to generate upload URL: {str(e)}")
