from fastapi.testclient import TestClient
from app.main import app
from app.db import create_db_and_tables, engine
from sqlmodel import Session, select
from app.models import User
from app.auth import get_password_hash

create_db_and_tables()
with Session(engine) as session:
    exists = session.exec(select(User).where(User.email == 'aiuser@example.com')).first()
    if not exists:
        u = User(email='aiuser@example.com', hashed_password=get_password_hash('pass'), display_name='AI User', role='student')
        session.add(u)
        session.commit()

client = TestClient(app)


def login_get_token(email='aiuser@example.com'):
    r = client.post('/auth/login', json={'email': email, 'password': 'pass'})
    assert r.status_code == 200
    return r.json()['access_token']


def test_ask_ai():
    # use a fresh user
    r = client.post('/auth/signup', json={'email': 'aiuser3@example.com', 'password': 'pass', 'role': 'student'})
    assert r.status_code in (200, 400)
    token = login_get_token(email='aiuser3@example.com')
    r = client.post('/ai/ask', json={'prompt': 'What is 2+2?'}, headers={'Authorization': f'Bearer {token}'})
    assert r.status_code == 200
    data = r.json()
    assert 'answer' in data


def test_ai_daily_limit():
    # create a fresh user to avoid prior usage
    r = client.post('/auth/signup', json={'email': 'aiuser2@example.com', 'password': 'pass', 'role': 'student'})
    assert r.status_code in (200, 400)
    token = login_get_token(email='aiuser2@example.com')
    # ensure clean usage record
    from app.db import engine
    from sqlmodel import Session, select
    from app.models import AIUsage
    from datetime import date
    with Session(engine) as s:
        rec = s.exec(select(AIUsage).where(AIUsage.user_id == (s.exec(select(User).where(User.email == 'aiuser2@example.com')).first()).id).where(AIUsage.period_start == date.today())).all()
        for rrec in rec:
            s.delete(rrec)
        s.commit()
    # simulate hitting limit
    for i in range(55):
        r = client.post('/ai/ask', json={'prompt': f'Question {i}'}, headers={'Authorization': f'Bearer {token}'})
        if i < 50:
            assert r.status_code == 200
        else:
            assert r.status_code == 429
            break
