import sqlite3
con=sqlite3.connect('dev.db')
cur=con.cursor()
try:
    cur.execute("INSERT INTO user (id, email, display_name, hashed_password, role, created_at) VALUES (?,?,?,?,?,?)",
                ('uuid-1','a@b.com','disp','hash','student','2026-01-14 02:13:42.088720'))
    con.commit()
    print('inserted ok')
except Exception as e:
    print('error', e)
    raise
