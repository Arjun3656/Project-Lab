import logging
from typing import Optional
from supabase import create_client
from app.core.config import settings

logger = logging.getLogger(__name__)

supabase = None  # type: Optional[object]

try:
    if settings.SUPABASE_URL and settings.SUPABASE_KEY:
        supabase = create_client(str(settings.SUPABASE_URL), settings.SUPABASE_KEY)
        logger.info("Supabase client initialized")
    else:
        logger.warning("Supabase URL or Key not configured")
except Exception as e:
    logger.error(f"Failed to initialize Supabase client: {e}")
    supabase = None
