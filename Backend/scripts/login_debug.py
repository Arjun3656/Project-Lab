from fastapi.testclient import TestClient
import sys
sys.path.insert(0, r'F:/Project Lab/Backend')
from app.main import app
from app.db import create_db_and_tables, engine
from sqlmodel import Session, select
from app.models import User
from app.auth import get_password_hash

create_db_and_tables()
client = TestClient(app)
# create user
with Session(engine) as s:
    exists = s.exec(select(User).where(User.email=='chatuser@example.com')).first()
    if not exists:
        u = User(email='chatuser@example.com', hashed_password=get_password_hash('pass'), display_name='Chat User', role='student')
        s.add(u); s.commit(); s.refresh(u)

r = client.post('/auth/login', json={'email':'chatuser@example.com', 'password':'pass'})
print('login status', r.status_code, r.text)
