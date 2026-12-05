import sqlite3
import sys

email = sys.argv[1].strip().lower()
conn = sqlite3.connect("events.db")
cur = conn.execute("UPDATE users SET is_admin = 1 WHERE email = ?", (email,))
conn.commit()
print("Admin set." if cur.rowcount else "No user with that email.")