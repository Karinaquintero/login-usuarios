import sqlite3

con = sqlite3.connect("example.db")
cur = con.cursor()

cur.execute("SELECT name, sql FROM sqlite_master WHERE type='table'")
print(cur.fetchall())

cur.execute("SELECT * FROM users")
for fila in cur.fetchall():
    print(fila)

email = input("Escribe el email: ")
cur.execute("SELECT * FROM users WHERE email = ?", (email,))
print(cur.fetchone())