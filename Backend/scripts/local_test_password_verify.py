import sys, os
# ensure Backend is on sys.path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))
from app.db import Session, engine
from app.models import User
from app.auth import get_password_hash, verify_password

with Session(engine) as session:
    u = User(email='pwtest@example.com', hashed_password=get_password_hash('TestPw123!'), display_name='pw', role='student')
    session.add(u)
    session.commit()
    session.refresh(u)
    print('created user id', u.id)

    fetched = session.exec(__import__('sqlmodel').select(User).where(User.email == 'pwtest@example.com')).first()
    print('fetched', fetched.email, fetched.hashed_password[:20])
    print('verify good:', verify_password('TestPw123!', fetched.hashed_password))
    print('verify bad:', verify_password('wrong', fetched.hashed_password))
