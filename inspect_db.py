import sqlite3
conn=sqlite3.connect('Backend/dev.db')
c=conn.cursor()
c.execute("SELECT sql FROM sqlite_master WHERE name='user'")
row=c.fetchone()
print(row[0] if row else 'no table')
print('--- columns ---')
c.execute("PRAGMA table_info('user')")
for r in c.fetchall():
    print(r)
conn.close()
