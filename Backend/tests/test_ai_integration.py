import os
# ensure local JWT mode for tests (disable Supabase remote verification)
os.environ.pop('SUPABASE_URL', None)
os.environ.pop('SUPABASE_JWKS_URL', None)
os.environ['DATABASE_URL'] = 'sqlite:///./test_temp.db'
from fastapi.testclient import TestClient
from app.main import app
from app.db import engine, create_db_and_tables
from sqlmodel import Session
from app.models import User, AIUsage
from app.auth import create_access_token

client = TestClient(app)


def setup_module(module):
    # ensure DB tables exist
    create_db_and_tables()


def test_ai_ask_increments_usage():
    # create a user in local DB and get token
    with Session(engine) as s:
        # create user with explicit id to avoid sqlite autoincrement issues in test env
        u = User(id=9999, email='int@test', display_name='Int', hashed_password='x', role='student')
        # remove existing if present
        try:
            existing = s.get(User, 9999)
            if existing:
                s.delete(existing)
                s.commit()
        except Exception:
            pass
        s.add(u)
        s.commit()
        s.refresh(u)
        token = create_access_token({'sub': str(u.id)})

    # quick local decode sanity check
    from app.auth import SECRET_KEY, ALGORITHM
    from jose import jwt as _jwt
    payload = _jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
    assert payload['sub'] == str(u.id)

    headers = {'Authorization': f'Bearer {token}'}
    # verify auth endpoint
    me = client.get('/auth/me', headers=headers)
    assert me.status_code == 200, me.text

    # call ai ask twice
    r1 = client.post('/ai/ask', json={'prompt': 'hello'}, headers=headers)
    assert r1.status_code in (200, 201), r1.text
    r2 = client.post('/ai/ask', json={'prompt': 'hello again'}, headers=headers)
    assert r2.status_code in (200, 201), r2.text

    # check usage rows for this user
    from sqlmodel import select
    with Session(engine) as s:
        rows = s.exec(select(AIUsage).where(AIUsage.user_id == str(u.id))).all()
        assert len(rows) >= 2
