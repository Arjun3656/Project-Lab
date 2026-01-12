from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_me_unauthorized():
    r = client.get('/auth/me')
    assert r.status_code == 401
