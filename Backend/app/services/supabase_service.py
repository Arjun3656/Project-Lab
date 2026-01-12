from supabase import create_client
from app.core.config import settings
from typing import Optional
import logging

logger = logging.getLogger(__name__)

class SupabaseService:
    def __init__(self):
        self.client = None
        self._initialize_client()
    
    def _initialize_client(self):
        """Initialize Supabase client with environment variables"""
        try:
            if settings.SUPABASE_URL and settings.SUPABASE_KEY:
                self.client = create_client(
                    str(settings.SUPABASE_URL),
                    settings.SUPABASE_KEY
                )
                logger.info("Supabase client initialized successfully")
            else:
                logger.warning("Supabase URL or Key not configured")
        except Exception as e:
            logger.error(f"Failed to initialize Supabase client: {e}")
            raise
    
    def get_client(self):
        """Get the Supabase client instance"""
        if not self.client:
            self._initialize_client()
        return self.client
    
    # User Management
    async def create_user(self, email: str, hashed_password: str, display_name: str, role: str = "student"):
        """Create a new user in Supabase"""
        client = self.get_client()
        try:
            data = {
                'email': email,
                'hashed_password': hashed_password,
                'display_name': display_name,
                'role': role
            }
            response = client.table('users').insert(data).execute()
            return response.data[0] if response.data else None
        except Exception as e:
            logger.error(f"Error creating user: {e}")
            raise
    
    async def get_user_by_email(self, email: str):
        """Get user by email"""
        client = self.get_client()
        try:
            response = client.table('users').select('*').eq('email', email).single().execute()
            return response.data if response.data else None
        except Exception as e:
            logger.error(f"Error getting user by email: {e}")
            return None
    
    async def get_user_by_id(self, user_id: str):
        """Get user by ID"""
        client = self.get_client()
        try:
            response = client.table('users').select('*').eq('id', user_id).single().execute()
            return response.data if response.data else None
        except Exception as e:
            logger.error(f"Error getting user by ID: {e}")
            return None
    
    # Course Management
    async def create_course(self, title: str, description: str, teacher_id: str, public: bool = True):
        """Create a new course"""
        client = self.get_client()
        try:
            data = {
                'title': title,
                'description': description,
                'teacher_id': teacher_id,
                'public': public
            }
            response = client.table('courses').insert(data).execute()
            return response.data[0] if response.data else None
        except Exception as e:
            logger.error(f"Error creating course: {e}")
            raise
    
    async def get_courses(self, public_only: bool = True, teacher_id: Optional[str] = None):
        """Get courses with optional filtering"""
        client = self.get_client()
        try:
            query = client.table('courses').select('*')
            
            if public_only:
                query = query.eq('public', True)
            
            if teacher_id:
                query = query.eq('teacher_id', teacher_id)
            
            response = query.order('created_at', desc=True).execute()
            return response.data if response.data else []
        except Exception as e:
            logger.error(f"Error getting courses: {e}")
            return []
    
    async def get_course_by_id(self, course_id: str):
        """Get course by ID"""
        client = self.get_client()
        try:
            response = client.table('courses').select('*').eq('id', course_id).single().execute()
            return response.data if response.data else None
        except Exception as e:
            logger.error(f"Error getting course by ID: {e}")
            return None
    
    # Resource Management
    async def create_resource(self, title: str, description: str, resource_type: str, 
                              visibility: str, uploaded_by: str, storage_path: Optional[str] = None):
        """Create a new resource"""
        client = self.get_client()
        try:
            data = {
                'title': title,
                'description': description,
                'resource_type': resource_type,
                'visibility': visibility,
                'uploaded_by': uploaded_by,
                'storage_path': storage_path
            }
            response = client.table('resources').insert(data).execute()
            return response.data[0] if response.data else None
        except Exception as e:
            logger.error(f"Error creating resource: {e}")
            raise
    
    async def get_resources(self, visibility: str = "public", uploaded_by: Optional[str] = None):
        """Get resources with optional filtering"""
        client = self.get_client()
        try:
            query = client.table('resources').select('*')
            
            if visibility != "all":
                query = query.eq('visibility', visibility)
            
            if uploaded_by:
                query = query.eq('uploaded_by', uploaded_by)
            
            response = query.order('created_at', desc=True).execute()
            return response.data if response.data else []
        except Exception as e:
            logger.error(f"Error getting resources: {e}")
            return []
    
    # Chat Management
    async def create_chat_room(self, title: str, course_id: Optional[str] = None, is_course_room: bool = True):
        """Create a new chat room"""
        client = self.get_client()
        try:
            data = {
                'title': title,
                'course_id': course_id,
                'is_course_room': is_course_room
            }
            response = client.table('chat_rooms').insert(data).execute()
            return response.data[0] if response.data else None
        except Exception as e:
            logger.error(f"Error creating chat room: {e}")
            raise
    
    async def get_chat_rooms(self, course_id: Optional[str] = None):
        """Get chat rooms with optional filtering"""
        client = self.get_client()
        try:
            query = client.table('chat_rooms').select('*')
            
            if course_id:
                query = query.eq('course_id', course_id)
            
            response = query.order('created_at', desc=True).execute()
            return response.data if response.data else []
        except Exception as e:
            logger.error(f"Error getting chat rooms: {e}")
            return []
    
    async def post_message(self, room_id: str, sender_id: str, content: str, meta: Optional[dict] = None):
        """Post a message to a chat room"""
        client = self.get_client()
        try:
            data = {
                'room_id': room_id,
                'sender_id': sender_id,
                'content': content,
                'meta': meta or {}
            }
            response = client.table('messages').insert(data).execute()
            return response.data[0] if response.data else None
        except Exception as e:
            logger.error(f"Error posting message: {e}")
            raise
    
    async def get_messages(self, room_id: str, limit: int = 100):
        """Get messages for a chat room"""
        client = self.get_client()
        try:
            response = (client.table('messages')
                       .select('*')
                       .eq('room_id', room_id)
                       .order('created_at', desc=False)
                       .limit(limit)
                       .execute())
            return response.data if response.data else []
        except Exception as e:
            logger.error(f"Error getting messages: {e}")
            return []
    
    # Meeting Management
    async def create_meeting(self, course_id: str, title: str, created_by: str, scheduled_at: Optional[str] = None):
        """Create a new meeting"""
        client = self.get_client()
        try:
            import uuid
            jitsi_room = str(uuid.uuid4())[:8]  # Generate short room ID
            
            data = {
                'course_id': course_id,
                'title': title,
                'jitsi_room': jitsi_room,
                'created_by': created_by,
                'scheduled_at': scheduled_at
            }
            response = client.table('meetings').insert(data).execute()
            return response.data[0] if response.data else None
        except Exception as e:
            logger.error(f"Error creating meeting: {e}")
            raise
    
    async def get_meetings(self, course_id: Optional[str] = None):
        """Get meetings with optional filtering"""
        client = self.get_client()
        try:
            query = client.table('meetings').select('*')
            
            if course_id:
                query = query.eq('course_id', course_id)
            
            response = query.order('created_at', desc=True).execute()
            return response.data if response.data else []
        except Exception as e:
            logger.error(f"Error getting meetings: {e}")
            return []
    
    # AI Usage Tracking
    async def track_ai_usage(self, user_id: str, prompt: str, response_meta: Optional[dict] = None, 
                           tokens_used: int = 0, cost_estimate: float = 0.0):
        """Track AI usage for analytics"""
        client = self.get_client()
        try:
            data = {
                'user_id': user_id,
                'prompt': prompt,
                'response_meta': response_meta or {},
                'tokens_used': tokens_used,
                'cost_estimate': cost_estimate
            }
            response = client.table('ai_requests').insert(data).execute()
            return response.data[0] if response.data else None
        except Exception as e:
            logger.error(f"Error tracking AI usage: {e}")
            return None
    
    async def get_ai_usage_stats(self, user_id: Optional[str] = None, days: int = 7):
        """Get AI usage statistics"""
        client = self.get_client()
        try:
            from datetime import datetime, timedelta
            
            start_date = datetime.utcnow() - timedelta(days=days)
            
            query = (client.table('ai_requests')
                      .select('*')
                      .gte('created_at', start_date.isoformat()))
            
            if user_id:
                query = query.eq('user_id', user_id)
            
            response = query.execute()
            return response.data if response.data else []
        except Exception as e:
            logger.error(f"Error getting AI usage stats: {e}")
            return []

# Global instance
supabase_service = SupabaseService()