from fastapi.testclient import TestClient
from app.main import app
from app.db import create_db_and_tables, engine
from sqlmodel import Session, select
from app.models import User
from app.auth import get_password_hash

create_db_and_tables()
with Session(engine) as session:
    exists = session.exec(select(User).where(User.email == 'edituser@example.com')).first()
    if not exists:
        u = User(email='edituser@example.com', hashed_password=get_password_hash('pass'), display_name='Edit User', role='student')
        session.add(u)
        session.commit()

client = TestClient(app)


def login_get_token(email='edituser@example.com'):
    r = client.post('/auth/login', json={'email': email, 'password': 'pass'})
    assert r.status_code == 200
    return r.json()['access_token']


def test_patch_profile():
    token = login_get_token()
    r = client.patch('/users/me', json={'display_name': 'Edited'}, headers={'Authorization': f'Bearer {token}'})
    assert r.status_code == 200
    assert r.json()['display_name'] == 'Edited'
