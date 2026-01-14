import sys
sys.path.insert(0, r'F:/Project Lab/Backend')
from app.db import create_db_and_tables, engine
create_db_and_tables()
from app.auth import get_password_hash
from sqlmodel import Session, select
from app.models import User
# create user
with Session(engine) as s:
    u = s.exec(select(User).where(User.email=='aiuser2@example.com')).first()
    if not u:
        u = User(email='aiuser2@example.com', hashed_password=get_password_hash('pass'), display_name='AI User2', role='student')
        s.add(u); s.commit(); s.refresh(u)
    uid = u.id
print('user id', uid)
from app.utils.rate_limiter import check_and_increment_usage
# Clear any AIUsage for today
from app.models import AIUsage
from datetime import date
with Session(engine) as s:
    recs = s.exec(select(AIUsage).where(AIUsage.user_id==uid, AIUsage.period_start==date.today())).all()
    for r in recs:
        s.delete(r)
    s.commit()

# Run loop
res=[]
for i in range(55):
    ok = check_and_increment_usage(str(uid), api='assistant', cost=1)
    res.append(ok)
print('results:', res.count(True), res.count(False))
print(res[:60])
