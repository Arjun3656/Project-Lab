# models package
from .user import *
from .resource import *
from .course import *
from .chat import *
from .ai_usage import *
from .meeting import *

# NOTE: New models (AIRequest, Enrollment, CourseProgress, CourseRating, Lesson)
# are defined in app/models.py (sibling file) to avoid duplicate table definitions.
# They should be imported directly from app.models (the file) not from this package.
# See db.py for example of how to import them.

# Backwards compatibility aliases expected by some routers
try:
    Message = ChatMessage
except NameError:
    pass
