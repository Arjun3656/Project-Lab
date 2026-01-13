from sqlmodel import SQLModel, create_engine, Session
import os
# Import from models package (directory) - these are the base models
from app.models import (
    User, Course, Resource, AIUsage, ChatRoom, Message, Meeting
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
    
    # Extract the new models (extend_existing=True prevents errors for duplicates)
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
    SQLModel.metadata.create_all(engine)


def get_session():
    with Session(engine) as session:
        yield session
