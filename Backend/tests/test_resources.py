from fastapi.testclient import TestClient
from app.main import app
from app.db import create_db_and_tables, engine
from sqlmodel import Session, select
from app.models import User
from app.auth import get_password_hash

create_db_and_tables()
with Session(engine) as session:
    exists = session.exec(select(User).where(User.email == 'resuser@example.com')).first()
    if not exists:
        u = User(email='resuser@example.com', hashed_password=get_password_hash('pass'), display_name='Res User', role='teacher')
        session.add(u)
        session.commit()

client = TestClient(app)


def login_get_token(email='resuser@example.com'):
    r = client.post('/auth/login', json={'email': email, 'password': 'pass'})
    assert r.status_code == 200
    return r.json()['access_token']


def test_create_resource():
    token = login_get_token()
    r = client.post('/resources/', json={'title': 'Notes1', 'description': 'Good notes', 'resource_type': 'note'}, headers={'Authorization': f'Bearer {token}'})
    assert r.status_code == 201
    data = r.json()
    assert 'upload' in data
    assert data['title'] == 'Notes1'


def test_list_resources():
    r = client.get('/resources/')
    assert r.status_code == 200
    arr = r.json()
    assert isinstance(arr, list)
