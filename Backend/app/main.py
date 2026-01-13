from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.api.routers import auth, courses
from contextlib import asynccontextmanager

@asynccontextmanager
async def lifespan(app: FastAPI):
    # Initialize database tables
    from app.db import create_db_and_tables
    create_db_and_tables()
    yield

app = FastAPI(title="AI Education Sample API", lifespan=lifespan)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth.router, prefix="/auth", tags=["auth"])
app.include_router(courses.router, prefix="/courses", tags=["courses"])

# additional routers
from app.api.routers import resources, ai, chat, meetings, users
from app.api import admin
app.include_router(resources.router, prefix="/resources", tags=["resources"])
app.include_router(ai.router, prefix="/ai", tags=["ai"])
app.include_router(chat.router, prefix="/chat", tags=["chat"])
app.include_router(meetings.router, prefix="/meetings", tags=["meetings"])
app.include_router(users.router, prefix="/users", tags=["users"])
app.include_router(admin.router, prefix="/admin", tags=["admin"])
@app.get("/health")
def health():
    return {"status": "ok"}
