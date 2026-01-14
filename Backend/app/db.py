from sqlmodel import SQLModel, create_engine, Session
import os
# Import from models package (directory) - kept for backwards compatibility
from app.models import (
    User as _PkgUser,
    Course as _PkgCourse,
    Resource as _PkgResource,
    AIUsage as _PkgAIUsage,
    ChatRoom as _PkgChatRoom,
    Message as _PkgMessage,
    Meeting as _PkgMeeting,
)

# Import new models directly from models.py file
# With extend_existing=True in models.py, we can safely import even duplicates
import importlib.util

# Get the path to models.py (sibling file)
_models_py_path = os.path.join(os.path.dirname(__file__), 'models.py')
if os.path.exists(_models_py_path):
    spec = importlib.util.spec_from_file_location("_app_models_py", _models_py_path)
    _models_py = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(_models_py)
    
    # Extract models from models.py (preferred, UUID/string ids)
    # extend_existing=True prevents errors for duplicates
    User = _PkgUser
    Course = getattr(_models_py, "Course", _PkgCourse)
    Resource = getattr(_models_py, "Resource", _PkgResource)
    AIUsage = getattr(_models_py, "AIUsage", _PkgAIUsage)
    ChatRoom = getattr(_models_py, "ChatRoom", _PkgChatRoom)
    Message = getattr(_models_py, "Message", _PkgMessage)
    Meeting = getattr(_models_py, "Meeting", _PkgMeeting)

    AIRequest = _models_py.AIRequest
    Enrollment = _models_py.Enrollment
    CourseProgress = _models_py.CourseProgress
    CourseRating = _models_py.CourseRating
    Lesson = _models_py.Lesson
else:
    raise ImportError("Cannot find models.py file")

DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./dev.db")
engine = create_engine(DATABASE_URL, echo=False)


def create_db_and_tables():
    # Recreate schema only once per test session to ensure model changes are applied
    # Use sentinel file to avoid dropping schema multiple times during pytest import of modules
    sentinel = os.path.join(os.path.dirname(__file__), '.db_initialized')
    if not os.path.exists(sentinel):
        SQLModel.metadata.drop_all(engine)
        SQLModel.metadata.create_all(engine)
        # create sentinel
        try:
            open(sentinel, 'w').close()
        except Exception:
            pass
    else:
        # ensure tables exist without dropping
        SQLModel.metadata.create_all(engine)


def get_session():
    with Session(engine) as session:
        yield session
