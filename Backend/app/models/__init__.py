# models package
from .user import *
from .resource import *
from .course import *
from .chat import *
from .ai_usage import *
from .meeting import *

# Backwards compatibility aliases expected by some routers
try:
    Message = ChatMessage
except NameError:
    pass
