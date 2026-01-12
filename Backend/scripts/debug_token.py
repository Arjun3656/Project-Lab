import sys
sys.path.append('..')
print('sys.path[0]', sys.path[0])
print('sys.path includes', '..' in sys.path, sys.path[-3:])
import requests
from jose import jwt
from app.auth import SECRET_KEY, ALGORITHM
r = requests.post('http://127.0.0.1:8001/auth/signup', json={'display_name':'D','email':'debug@example.test','password':'pass','role':'student'})
print('signup status', r.status_code, r.text)
token = r.json().get('access_token')
print('token', token)
try:
    payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
    print('decoded payload', payload)
except Exception as e:
    print('decode exception', e)
