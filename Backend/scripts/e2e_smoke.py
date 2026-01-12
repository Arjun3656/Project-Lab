import requests
import os
import time

BASE = os.environ.get('API_BASE', 'http://127.0.0.1:8001')

print('Using backend', BASE)

# signup user
u = {
  'display_name': 'Smoke User',
  'email': f'smoke+{int(time.time())}@example.test',
  'password': 'pass123',
  'role': 'student'
}
print('Signing up user', u['email'])
res = requests.post(f'{BASE}/auth/signup', json=u)
print('signup', res.status_code, res.text)
if res.status_code != 200:
    print('Signup failed, trying login')
    # try login
    r = requests.post(f'{BASE}/auth/login', json={'display_name': '', 'email': u['email'], 'password': u['password'], 'role': u['role']})
    print('login', r.status_code, r.text)
    token = r.json().get('access_token')
else:
    token = res.json().get('access_token')

if not token:
    raise SystemExit('No token from signup/login')

headers = {'Authorization': f'Bearer {token}'}
print('Got token, calling /auth/me')
me = requests.get(f'{BASE}/auth/me', headers=headers)
print('me', me.status_code, me.json())

print('Calling AI ask')
ai = requests.post(f'{BASE}/ai/ask', json={'prompt': 'summarize: This is a short test to ensure AI endpoint works'}, headers=headers)
print('ai', ai.status_code, ai.text)

print('Creating chat room')
cr = requests.post(f'{BASE}/chat', json={'title': 'Smoke Room'}, headers=headers)
print('create room', cr.status_code, cr.text)
room_id = None
if cr.status_code == 200:
    room_id = cr.json().get('id')

if room_id:
    print('Posting message to room', room_id)
    pm = requests.post(f'{BASE}/chat/{room_id}/messages', json={'content': 'Hello from smoke test'}, headers=headers)
    print('post msg', pm.status_code, pm.text)
    msgs = requests.get(f'{BASE}/chat/{room_id}/messages')
    print('messages', msgs.status_code, msgs.text)

print('E2E smoke done')

# Try admin view (create admin user)
admin_email = 'smoke-admin@example.test'
with requests.Session() as s:
    # create admin locally by calling signup (if your app uses local JWT this will work)
    a = {'display_name': 'Smoke Admin', 'email': admin_email, 'password': 'adminpass', 'role': 'admin'}
    r = s.post(f'{BASE}/auth/signup', json=a)
    print('admin signup', r.status_code)
    token_admin = r.json().get('access_token')
    if token_admin:
        r2 = s.get(f'{BASE}/admin/ai/usage', headers={'Authorization': f'Bearer {token_admin}'})
        print('admin usage', r2.status_code, r2.text)
    else:
        print('admin token missing; skip admin usage')