from fastapi import APIRouter, Depends, HTTPException, UploadFile, File
from app.core.security import get_current_user
from app.db import get_session
from sqlmodel import select
from app.models import Resource
from pydantic import BaseModel
from app.services.storage import create_signed_upload_url

router = APIRouter()

class ResourceIn(BaseModel):
    title: str
    description: str | None = None
    resource_type: str | None = None
    visibility: str = 'public'

@router.get('/')
async def list_resources(session=Depends(get_session)):
    return session.exec(select(Resource)).all()

@router.post('/', status_code=201)
async def create_resource(payload: ResourceIn, user=Depends(get_current_user), session=Depends(get_session)):
    # create metadata and give signed upload info
    signed = create_signed_upload_url(payload.title)
    r = Resource(title=payload.title, description=payload.description, resource_type=payload.resource_type, visibility=payload.visibility, uploaded_by=getattr(user, 'id', None), storage_path=signed['storage_path'])
    session.add(r)
    session.commit()
    session.refresh(r)
    return {**r.model_dump(), 'upload': signed}

@router.get('/{resource_id}')
async def get_resource(resource_id: str, session=Depends(get_session)):
    r = session.get(Resource, resource_id)
    if not r:
        raise HTTPException(404, 'Not found')
    return r

# simple upload endpoint for local fallback (multipart)
@router.post('/{resource_id}/upload')
async def upload_file(resource_id: str, file: UploadFile = File(...), session=Depends(get_session)):
    r = session.get(Resource, resource_id)
    if not r:
        raise HTTPException(404, 'Not found')
    # Only local mode: write file
    if r.storage_path and r.storage_path.startswith('supabase://'):
        raise HTTPException(400, 'Upload should be done directly to Supabase storage with signed URL')
    # write file
    with open(r.storage_path, 'wb') as fh:
        content = await file.read()
        fh.write(content)
    return {'status': 'ok', 'path': r.storage_path}
