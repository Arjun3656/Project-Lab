import httpx
import sys

BASE = 'http://127.0.0.1:8000'

client = httpx.Client(timeout=10.0)

def ok(resp, expect=200):
    print(f"{resp.request.method} {resp.request.url} -> {resp.status_code}")
    try:
        print(resp.json())
    except Exception:
        print(resp.text)
    return resp.status_code == expect


def main():
    # Health
    print('--- HEALTH ---')
    r = client.get(f"{BASE}/health")
    if not ok(r, 200):
        print('Health check failed')
        sys.exit(2)

    # Login seeded teacher
    print('\n--- TEACHER LOGIN ---')
    r = client.post(f"{BASE}/auth/login", json={'email':'teacher@example.com','password':'password'})
    if not ok(r, 200):
        print('Teacher login failed')
        sys.exit(2)
    teacher_token = r.json().get('access_token')

    # Signup student
    print('\n--- STUDENT SIGNUP ---')
    r = client.post(f"{BASE}/auth/signup", json={'email':'student@example.com','password':'password','role':'student'})
    if not ok(r, 200) and r.status_code != 400:
        print('Student signup failed')
        sys.exit(2)

    # Student login
    print('\n--- STUDENT LOGIN ---')
    r = client.post(f"{BASE}/auth/login", json={'email':'student@example.com','password':'password'})
    if not ok(r, 200):
        print('Student login failed')
        sys.exit(2)
    student_token = r.json().get('access_token')

    # Student attempts to create course (should 403)
    print('\n--- STUDENT CREATE COURSE (expect 403) ---')
    r = client.post(f"{BASE}/courses", json={'title':'Bad Course','description':'Should fail','public':True}, headers={'Authorization':f'Bearer {student_token}'})
    if r.status_code == 403:
        print('Student prevented from creating course (OK)')
    else:
        print('Student create course: unexpected status')
        ok(r)

    # Teacher creates course
    print('\n--- TEACHER CREATE COURSE ---')
    r = client.post(f"{BASE}/courses", json={'title':'Physics 101','description':'Intro to Physics','public':True}, headers={'Authorization':f'Bearer {teacher_token}'})
    if not ok(r, 200):
        print('Teacher create course failed')
        sys.exit(2)

    # List courses
    print('\n--- LIST COURSES ---')
    r = client.get(f"{BASE}/courses")
    if not ok(r, 200):
        print('List courses failed')
        sys.exit(2)
    courses = r.json()
    titles = [c.get('title') for c in courses]
    print('Courses titles:', titles)

    print('\nALL TESTS COMPLETED')

if __name__ == '__main__':
    main()
