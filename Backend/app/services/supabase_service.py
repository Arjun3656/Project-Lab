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
        # Fallback to local DB when Supabase client not configured
        if not self.client:
            try:
                from app.db import engine
                from sqlmodel import Session
                from app.models import User

                with Session(engine) as s:
                    u = User(email=email, hashed_password=hashed_password, display_name=display_name, role=role)
                    s.add(u)
                    s.commit()
                    s.refresh(u)
                    return u.model_dump()
            except Exception as e:
                logger.error(f"Error creating user (local): {e}")
                raise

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
        if not self.client:
            try:
                from app.db import engine
                from sqlmodel import Session, select
                from app.models import User

                with Session(engine) as s:
                    u = s.exec(select(User).where(User.email == email)).first()
                    return u.model_dump() if u else None
            except Exception as e:
                logger.error(f"Error getting user by email (local): {e}")
                return None

        client = self.get_client()
        try:
            response = client.table('users').select('*').eq('email', email).single().execute()
            return response.data if response.data else None
        except Exception as e:
            logger.error(f"Error getting user by email: {e}")
            return None

    async def get_user_by_id(self, user_id: str):
        """Get user by ID"""
        if not self.client:
            try:
                from app.db import engine
                from sqlmodel import Session, select
                from app.models import User

                with Session(engine) as s:
                    u = s.exec(select(User).where(User.id == user_id)).first()
                    return u.model_dump() if u else None
            except Exception as e:
                logger.error(f"Error getting user by ID (local): {e}")
                return None

        client = self.get_client()
        try:
            response = client.table('users').select('*').eq('id', user_id).single().execute()
            return response.data if response.data else None
        except Exception as e:
            logger.error(f"Error getting user by ID: {e}")
            return None

    async def get_all_users(self):
        """Get all users"""
        if not self.client:
            try:
                from app.db import engine
                from sqlmodel import Session, select
                from app.models import User

                with Session(engine) as s:
                    users = s.exec(select(User)).all()
                    return [u.model_dump() for u in users]
            except Exception as e:
                logger.error(f"Error getting all users (local): {e}")
                return []

        client = self.get_client()
        try:
            response = client.table('users').select('*').execute()
            return response.data if response.data else []
        except Exception as e:
            logger.error(f"Error getting all users: {e}")
            return []

    async def update_user(self, user_id: str, updates: dict):
        """Update user fields"""
        if not self.client:
            try:
                from app.db import engine
                from sqlmodel import Session
                from app.models.user import User

                with Session(engine) as s:
                    u = s.get(User, user_id)
                    if not u:
                        return None
                    for k, v in updates.items():
                        setattr(u, k, v)
                    s.add(u)
                    s.commit()
                    s.refresh(u)
                    return u.model_dump()
            except Exception as e:
                logger.error(f"Error updating user (local): {e}")
                return None

        client = self.get_client()
        try:
            response = client.table('users').update(updates).eq('id', user_id).execute()
            return response.data[0] if response.data else None
        except Exception as e:
            logger.error(f"Error updating user: {e}")
            return None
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
        # Fallback to local DB when Supabase client not configured
        if not self.client:
            try:
                from app.db import engine
                from sqlmodel import Session, select
                from app.models import Course

                with Session(engine) as s:
                    stmt = select(Course)
                    if public_only:
                        stmt = stmt.where(Course.public == True)
                    if teacher_id:
                        stmt = stmt.where(Course.teacher_id == teacher_id)
                    courses = s.exec(stmt.order_by(Course.created_at.desc())).all()
                    return [c.model_dump() for c in courses]
            except Exception as e:
                logger.error(f"Error getting courses (local): {e}")
                return []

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
        # Fallback to local DB when Supabase client not configured
        if not self.client:
            try:
                from app.db import engine
                from sqlmodel import Session
                from app.models import Resource

                with Session(engine) as s:
                    r = Resource(title=title, description=description, resource_type=resource_type, visibility=visibility, uploaded_by=uploaded_by, storage_path=storage_path)
                    s.add(r)
                    s.commit()
                    s.refresh(r)
                    return r.model_dump()
            except Exception as e:
                logger.error(f"Error creating resource (local): {e}")
                raise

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
        # Fallback to local DB when Supabase client not configured
        if not self.client:
            try:
                from app.db import engine
                from sqlmodel import Session, select
                from app.models import Resource

                with Session(engine) as s:
                    stmt = select(Resource)
                    if visibility != "all":
                        stmt = stmt.where(Resource.visibility == visibility)
                    if uploaded_by:
                        stmt = stmt.where(Resource.uploaded_by == uploaded_by)
                    resources = s.exec(stmt.order_by(Resource.created_at.desc())).all()
                    return [r.model_dump() for r in resources]
            except Exception as e:
                logger.error(f"Error getting resources (local): {e}")
                return []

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
        # Fallback to local DB when Supabase client not configured
        if not self.client:
            try:
                from app.db import engine
                from sqlmodel import Session
                from app.models import ChatRoom

                with Session(engine) as s:
                    room = ChatRoom(title=title, course_id=course_id, is_course_room=is_course_room)
                    s.add(room)
                    s.commit()
                    s.refresh(room)
                    return room.model_dump()
            except Exception as e:
                logger.error(f"Error creating chat room (local): {e}")
                raise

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
        # Fallback to local DB when Supabase client not configured
        if not self.client:
            try:
                from app.db import engine
                from sqlmodel import Session, select
                from app.models import ChatRoom

                with Session(engine) as s:
                    stmt = select(ChatRoom)
                    if course_id:
                        stmt = stmt.where(ChatRoom.course_id == course_id)
                    rooms = s.exec(stmt.order_by(ChatRoom.created_at.desc())).all()
                    return [r.model_dump() for r in rooms]
            except Exception as e:
                logger.error(f"Error getting chat rooms (local): {e}")
                return []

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
        # Fallback to local DB when Supabase client not configured
        if not self.client:
            try:
                from app.db import engine
                from sqlmodel import Session
                from app.models import Message as ChatMessage

                with Session(engine) as s:
                    msg = ChatMessage(room_id=room_id, sender_id=sender_id, content=content, meta=meta or {})
                    s.add(msg)
                    s.commit()
                    s.refresh(msg)
                    return msg.model_dump()
            except Exception as e:
                logger.error(f"Error posting message (local): {e}")
                raise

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
        # Fallback to local DB when Supabase client not configured
        if not self.client:
            try:
                from app.db import engine
                from sqlmodel import Session, select
                from app.models import Message as ChatMessage

                with Session(engine) as s:
                    stmt = select(ChatMessage).where(ChatMessage.room_id == room_id).order_by(ChatMessage.created_at)
                    msgs = s.exec(stmt).all()
                    return [m.model_dump() for m in msgs]
            except Exception as e:
                logger.error(f"Error getting messages (local): {e}")
                return []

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
        # Fallback to local DB when Supabase client not configured
        if not self.client:
            try:
                import uuid
                from app.db import engine
                from sqlmodel import Session
                from app.models import Meeting

                jitsi_room = str(uuid.uuid4())[:8]
                with Session(engine) as s:
                    m = Meeting(course_id=course_id, title=title, jitsi_room=jitsi_room, created_by=created_by, scheduled_at=scheduled_at)
                    s.add(m)
                    s.commit()
                    s.refresh(m)
                    return m.model_dump()
            except Exception as e:
                logger.error(f"Error creating meeting (local): {e}")
                raise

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
        # Fallback to local DB when Supabase client not configured
        if not self.client:
            try:
                from app.db import engine
                from sqlmodel import Session, select
                from app.models import Meeting

                with Session(engine) as s:
                    stmt = select(Meeting)
                    if course_id:
                        stmt = stmt.where(Meeting.course_id == course_id)
                    meetings = s.exec(stmt.order_by(Meeting.created_at.desc())).all()
                    return [m.model_dump() for m in meetings]
            except Exception as e:
                logger.error(f"Error getting meetings (local): {e}")
                return []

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

    async def record_ai_usage(self, user_id: str, api: str, tokens: int, prompt: Optional[str] = None, response: Optional[str] = None):
        """Record AI usage both in ai_requests and daily AIUsage for rate limits
        Falls back to local DB if Supabase client not available."""
        # Local DB fallback
        if not self.client:
            try:
                from app.db import engine
                from sqlmodel import Session
                from app.models import AIRequest

                with Session(engine) as s:
                    ar = AIRequest(user_id=user_id, prompt=prompt, response_meta={'response': response} if response else {}, tokens_used=tokens)
                    s.add(ar)
                    s.commit()
                    s.refresh(ar)
                    return ar.model_dump()
            except Exception as e:
                logger.error(f"Error recording AI usage (local): {e}")
                return None

        # If supabase client configured, insert to ai_requests table
        try:
            return await self.track_ai_usage(user_id=user_id, prompt=prompt or "", response_meta={'response': response} if response else {}, tokens_used=tokens)
        except Exception as e:
            logger.error(f"Error recording AI usage: {e}")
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

    async def get_ai_usage(self, user_id: Optional[str] = None, start_date: Optional[str] = None, end_date: Optional[str] = None):
        """Get AI usage between ISO-formatted start and end date strings"""
        client = self.get_client()
        try:
            query = client.table('ai_requests').select('*')

            if start_date:
                query = query.gte('created_at', start_date)
            if end_date:
                query = query.lte('created_at', end_date)
            if user_id:
                query = query.eq('user_id', user_id)

            response = query.execute()
            return response.data if response.data else []
        except Exception as e:
            logger.error(f"Error getting AI usage: {e}")
            return []

# Global instance
supabase_service = SupabaseService()