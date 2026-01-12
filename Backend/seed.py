from app.db import create_db_and_tables, engine
from sqlmodel import Session
from app.models import User
from app.auth import get_password_hash

if __name__ == '__main__':
    create_db_and_tables()
    with Session(engine) as session:
        exists = session.query(User).filter(User.email == 'teacher@example.com').first()
        if not exists:
            user = User(email='teacher@example.com', hashed_password=get_password_hash('password'), display_name='Demo Teacher', role='teacher')
            session.add(user)
            session.commit()
            print('Created teacher user: teacher@example.com / password')
        else:
            print('Teacher user already exists')
