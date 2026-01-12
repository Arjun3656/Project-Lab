from app.db import create_db_and_tables, engine
from sqlmodel import Session, select
from app.models import AIUsage, User
from app.auth import get_password_hash

create_db_and_tables()
with Session(engine) as session:
    u = session.exec(select(User).where(User.email == 'aiuser2@example.com')).first()
    print('User:', u)
    if not u:
        from app.models import User
        nu = User(email='aiuser2@example.com', hashed_password=get_password_hash('pass'), display_name='AI2', role='student')
        session.add(nu)
        session.commit()
        u = nu
    usages = session.exec(select(AIUsage).where(AIUsage.user_id == u.id)).all()
    print('Usages:', usages)
    for use in usages:
        print(use.id, use.user_id, use.period_start, use.usage_count)
