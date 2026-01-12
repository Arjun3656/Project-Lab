from fastapi.testclient import TestClient
from app.main import app
from app.db import create_db_and_tables, engine
from sqlmodel import Session, select
from app.models import User
from app.auth import get_password_hash

create_db_and_tables()
with Session(engine) as session:
    exists = session.exec(select(User).where(User.email == 'meetuser@example.com')).first()
    if not exists:
        u = User(email='meetuser@example.com', hashed_password=get_password_hash('pass'), display_name='Meet User', role='teacher')
        session.add(u)
        session.commit()

client = TestClient(app)

def login_get_token(email='meetuser@example.com'):
    r = client.post('/auth/login', json={'email': email, 'password': 'pass'})
    assert r.status_code == 200
    return r.json()['access_token']


def test_create_and_get_meeting():
    token = login_get_token()
    r = client.post('/meetings/', json={'course_id': 'course1', 'title': 'Live Class'}, headers={'Authorization': f'Bearer {token}'})
    assert r.status_code == 200
    data = r.json()
    assert 'join_url' in data
    mid = data['id']
    r = client.get(f'/meetings/{mid}')
    assert r.status_code == 200
    m = r.json()
    assert 'join_url' in m
