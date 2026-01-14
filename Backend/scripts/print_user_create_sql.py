import sqlite3, os
p='dev.db'
if not os.path.exists(p):
    print('DB not found:', p)
else:
    con=sqlite3.connect(p)
    cur=con.cursor()
    cur.execute("SELECT sql FROM sqlite_master WHERE tbl_name='user'")
    print(cur.fetchone())
