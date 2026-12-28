import sqlite3

con = sqlite3.connect("example.db")
cur = con.cursor()

cur.execute("ALTER TABLE users ADD COLUMN password TEXT")
cur.execute("UPDATE users SET password = ? WHERE email = ?", ("1234", "karinaquintero@hotmail.com"))
con.commit()

cur.execute("SELECT email, password FROM users WHERE email = ?", ("karinaquintero@hotmail.com",))
print(cur.fetchone())

con.close()