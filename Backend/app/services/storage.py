import os
import uuid
from typing import Optional

from app.core.config import settings


def make_local_upload_dir():
    d = os.path.join(os.getcwd(), 'uploads')
    os.makedirs(d, exist_ok=True)
    return d


def create_signed_upload_url(filename: str, content_type: str = 'application/octet-stream') -> dict:
    """If SUPABASE not configured, return local path info as fallback. If SUPABASE configured, return policy using supabase storage URLs.
    This is a simple helper for the sample app."""
    if getattr(settings, 'SUPABASE_URL', None) and getattr(settings, 'SUPABASE_KEY', None):
        # In production: call Supabase storage API to create signed URL (or let client use anon key)
        # For now, return placeholder; frontend should upload directly to supabase if configured
        return {
            'upload_url': None,
            'storage_path': f'supabase://bucket/{uuid.uuid4()}_{filename}',
            'method': 'supabase'
        }
    else:
        d = make_local_upload_dir()
        path = os.path.join(d, f"{uuid.uuid4()}_{filename}")
        return {
            'upload_url': None,
            'storage_path': path,
            'method': 'local'
        }
