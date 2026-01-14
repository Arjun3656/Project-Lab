from fastapi.testclient import TestClient
from app.main import app
from app.db import create_db_and_tables, engine
from sqlmodel import Session, select
from app.models import User, AIUsage
from app.auth import get_password_hash
from datetime import date

create_db_and_tables()
client = TestClient(app)

# ensure user exists
r = client.post('/auth/signup', json={'email':'aiuser2@example.com','password':'pass','role':'student'})
print('signup', r.status_code)

r = client.post('/auth/login', json={'email':'aiuser2@example.com','password':'pass'})
print('login', r.status_code)
token = r.json()['access_token']

# clear ai usage records for today
with Session(engine) as s:
    recs = s.exec(select(AIUsage).where(AIUsage.user_id == (s.exec(select(User).where(User.email == 'aiuser2@example.com')).first()).id).where(AIUsage.period_start == date.today())).all()
    for rr in recs:
        s.delete(rr)
    s.commit()

for i in range(55):
    r = client.post('/ai/ask', json={'prompt': f'Question {i}'}, headers={'Authorization': f'Bearer {token}'})
    print(i, r.status_code)
    if r.status_code == 429:
        print('Rate limited at', i)
        break
