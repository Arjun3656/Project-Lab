import sqlite3, os
p='dev.db'
if not os.path.exists(p):
    print('DB not found:', p)
else:
    con=sqlite3.connect(p)
    cur=con.cursor()
    cur.execute("PRAGMA table_info('user')")
    rows=cur.fetchall()
    print('user table columns:')
    for r in rows:
        print(r)
