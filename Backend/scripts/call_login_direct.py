import sys, os, asyncio
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))
from app.api.routers.auth import login
from app.schemas import UserLogin
from app.db import engine
from sqlmodel import Session

async def run():
    payload = UserLogin(email='pwtest@example.com', password='TestPw123!')
    with Session(engine) as session:
        token = await login(payload, session)
        print('login returned', token)

asyncio.run(run())
