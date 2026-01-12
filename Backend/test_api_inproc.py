from fastapi.testclient import TestClient
from app.main import app

# Ensure DB has seeded teacher user for tests
from app.db import create_db_and_tables, engine
from sqlmodel import Session, select
from app.models import User
from app.auth import get_password_hash

create_db_and_tables()
with Session(engine) as session:
    exists = session.exec(select(User).where(User.email == 'teacher@example.com')).first()
    if not exists:
        user = User(email='teacher@example.com', hashed_password=get_password_hash('password'), display_name='Demo Teacher', role='teacher')
        session.add(user)
        session.commit()

client = TestClient(app)

def ok(resp, expect=200):
    print(f"{resp.request.method} {resp.request.url} -> {resp.status_code}")
    try:
        print(resp.json())
    except Exception:
        print(resp.text)
    return resp.status_code == expect


def main():
    print('--- HEALTH ---')
    r = client.get('/health')
    if not ok(r, 200):
        print('Health failed')
        return

    print('\n--- TEACHER LOGIN ---')
    r = client.post('/auth/login', json={'email':'teacher@example.com','password':'password'})
    if not ok(r, 200):
        print('Teacher login failed')
        return
    teacher_token = r.json().get('access_token')

    print('\n--- STUDENT SIGNUP ---')
    r = client.post('/auth/signup', json={'email':'student2@example.com','password':'password','role':'student'})
    if r.status_code not in (200, 400):
        print('Student signup failed')
        return
    ok(r)

    print('\n--- STUDENT LOGIN ---')
    r = client.post('/auth/login', json={'email':'student2@example.com','password':'password'})
    if not ok(r, 200):
        print('Student login failed')
        return
    student_token = r.json().get('access_token')

    print('\n--- STUDENT CREATE COURSE (expect 403) ---')
    r = client.post('/courses', json={'title':'Bad Course','description':'Should fail','public':True}, headers={'Authorization':f'Bearer {student_token}'})
    if r.status_code == 403:
        print('Student prevented from creating course (OK)')
    else:
        print('Student create course unexpected')
        ok(r)

    print('\n--- TEACHER CREATE COURSE ---')
    r = client.post('/courses', json={'title':'Physics 101','description':'Intro to Physics','public':True}, headers={'Authorization':f'Bearer {teacher_token}'})
    if not ok(r, 200):
        print('Teacher create failed')
        return

    print('\n--- LIST COURSES ---')
    r = client.get('/courses')
    if not ok(r, 200):
        print('List fail')
        return
    courses = r.json()
    print('Course titles:', [c.get('title') for c in courses])

    print('\nALL IN-PROC TESTS COMPLETED')

if __name__ == '__main__':
    main()
