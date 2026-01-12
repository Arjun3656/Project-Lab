from fastapi import APIRouter, HTTPException
from app.core.supabase_client import supabase
from app.models.user import UserCreate

router = APIRouter(prefix="/auth", tags=["Auth"])

@router.post("/signup")
def signup(user: UserCreate):
    auth_user = supabase.auth.sign_up({
        "email": user.email,
        "password": user.password
    })

    if not auth_user.user:
        raise HTTPException(status_code=400, detail="Signup failed")

    supabase.table("users").insert({
        "id": auth_user.user.id,
        "name": user.name,
        "email": user.email,
        "role": user.role
    }).execute()

    return {"message": "User created successfully"}


@router.post("/login")
def login(email: str, password: str):
    auth = supabase.auth.sign_in_with_password({
        "email": email,
        "password": password
    })
    return auth
