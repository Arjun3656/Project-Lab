import requests, time
BASE='http://127.0.0.1:8001'
# wait for server
for i in range(5):
    try:
        r=requests.get(BASE+'/', timeout=1)
        break
    except Exception as e:
        time.sleep(0.5)

print('Signup request')
r = requests.post(BASE+'/auth/signup', json={'display_name':'T2','email':'t2@example.com','password':'Password123!','role':'student'})
print('signup', r.status_code, r.text)
print('Login request')
r2 = requests.post(BASE+'/auth/login', json={'email':'t2@example.com','password':'Password123!'})
print('login', r2.status_code, r2.text)
if r2.status_code==200:
    token = r2.json().get('access_token')
    r3 = requests.get(BASE+'/courses', headers={'Authorization':f'Bearer {token}'}, params={'sort_by':'popular'})
    print('courses', r3.status_code, r3.text)
else:
    print('login failed')
