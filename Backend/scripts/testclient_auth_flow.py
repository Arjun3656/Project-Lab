from fastapi.testclient import TestClient
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))
from app.main import app
client = TestClient(app)

# list routes for debugging
print('Registered routes:')
for r in app.routes:
    print(r.path)

resp = client.post('/auth/signup', json={'display_name':'tc','email':'tc@example.com','password':'Password123!','role':'student'})
print('signup', resp.status_code, resp.json())
resp2 = client.post('/auth/login', json={'email':'tc@example.com','password':'Password123!'})
print('login', resp2.status_code, resp2.json())
if resp2.status_code == 200:
    token = resp2.json().get('access_token')
    r = client.get('/courses', headers={'Authorization':f'Bearer {token}'}, params={'sort_by':'popular'})
    print('courses', r.status_code, r.json())
else:
    print('login failed')
