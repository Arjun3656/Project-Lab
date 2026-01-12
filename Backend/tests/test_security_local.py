from fastapi.testclient import TestClient
from app.main import app
from app.db import create_db_and_tables, engine
from sqlmodel import Session, select
from app.models import User
from app.auth import get_password_hash

create_db_and_tables()
with Session(engine) as session:
    exists = session.exec(select(User).where(User.email == 'localtest@example.com')).first()
    if not exists:
        u = User(email='localtest@example.com', hashed_password=get_password_hash('pass'), display_name='Local Test', role='student')
        session.add(u)
        session.commit()

client = TestClient(app)


def test_me_endpoint():
    r = client.post('/auth/login', json={'email':'localtest@example.com','password':'pass'})
    assert r.status_code == 200
    token = r.json()['access_token']
    r = client.get('/auth/me', headers={'Authorization': f'Bearer {token}'})
    assert r.status_code == 200
    data = r.json()
    assert data['email'] == 'localtest@example.com'
    assert data['role'] == 'student'
