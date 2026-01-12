from fastapi.testclient import TestClient
from app.main import app
from app.db import create_db_and_tables, engine
from sqlmodel import Session, select
from app.models import User
from app.auth import get_password_hash

create_db_and_tables()
with Session(engine) as session:
    exists = session.exec(select(User).where(User.email == 'chatuser@example.com')).first()
    if not exists:
        u = User(email='chatuser@example.com', hashed_password=get_password_hash('pass'), display_name='Chat User', role='student')
        session.add(u)
        session.commit()

client = TestClient(app)


def login_get_token(email='chatuser@example.com'):
    r = client.post('/auth/login', json={'email': email, 'password': 'pass'})
    assert r.status_code == 200
    return r.json()['access_token']


def test_chat_room_and_messages():
    token = login_get_token()
    # create room
    r = client.post('/chat/', json={'course_id': 'course1', 'title': 'Room1'}, headers={'Authorization': f'Bearer {token}'})
    assert r.status_code == 200
    room = r.json()
    # post message
    r = client.post(f"/chat/{room['id']}/messages", json={'content': 'Hello world'}, headers={'Authorization': f'Bearer {token}'})
    assert r.status_code == 200
    msg = r.json()
    assert msg['content'] == 'Hello world'
    # list messages
    r = client.get(f"/chat/{room['id']}/messages")
    assert r.status_code == 200
    arr = r.json()
    assert any(m['content'] == 'Hello world' for m in arr)
