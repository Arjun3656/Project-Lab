import requests
BASE='http://127.0.0.1:8001'
print('Signup...')
r = requests.post(BASE+'/auth/signup', json={'display_name':'T1','email':'t1@example.com','password':'Password123!','role':'student'})
print(r.status_code, r.text)
print('Login...')
r2 = requests.post(BASE+'/auth/login', json={'email':'t1@example.com','password':'Password123!'})
print(r2.status_code, r2.text)
if r2.status_code==200:
    token = r2.json().get('access_token')
    print('Token:', token[:20])
    r3 = requests.get(BASE+'/courses', headers={'Authorization':f'Bearer {token}'}, params={'sort_by':'popular'})
    print('Courses:', r3.status_code, r3.text)
else:
    print('Login failed')
