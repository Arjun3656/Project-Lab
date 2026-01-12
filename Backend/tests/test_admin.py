import os
os.environ.pop('SUPABASE_URL', None)
os.environ.pop('SUPABASE_JWKS_URL', None)
os.environ['DATABASE_URL'] = 'sqlite:///./test_temp_admin.db'
from fastapi.testclient import TestClient
from app.main import app
from app.db import create_db_and_tables, engine
from sqlmodel import Session
from app.models import User
from app.auth import create_access_token

client = TestClient(app)


def setup_module(module):
    create_db_and_tables()


def test_admin_ai_usage_view():
    with Session(engine) as s:
        # create admin user
        admin = User(id=5000, email='admin@test', display_name='Admin', hashed_password='x', role='admin')
        existing = s.get(User, 5000)
        if existing:
            s.delete(existing)
            s.commit()
        s.add(admin)
        s.commit()
        s.refresh(admin)
    token = create_access_token({'sub': str(admin.id)})
    headers = {'Authorization': f'Bearer {token}'}
    r = client.get('/admin/ai/usage', headers=headers)
    # debug: check openapi paths
    openapi = client.get('/openapi.json')
    paths = openapi.json().get('paths', {})
    assert '/admin/ai/usage' in paths, f"admin route missing in openapi: {list(paths.keys())[:20]}"
    assert r.status_code == 200
    assert 'totals' in r.json()