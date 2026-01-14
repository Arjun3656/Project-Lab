import sqlite3, os
p='dev.db'
if not os.path.exists(p):
    print('DB not found',p)
else:
    con=sqlite3.connect(p)
    cur=con.cursor()
    for r in cur.execute("SELECT id,email,display_name,hashed_password,role,created_at FROM user").fetchall():
        print(r)
