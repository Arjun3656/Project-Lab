from fastapi import FastAPI
from app.api import auth, courses

app = FastAPI(title="AI Education Platform")

app.include_router(auth.router)
app.include_router(courses.router)

@app.get("/")
def root():
    return {"status": "Backend running"}
