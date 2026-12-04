import os
import sqlite3

BASE_DIR = os.path.abspath(os.path.dirname(__file__))
DB_PATH = os.path.join(BASE_DIR, "events.db")
MIGRATIONS_DIR = os.path.join(BASE_DIR, "migrations")

conn = sqlite3.connect(DB_PATH)
conn.execute(
    "CREATE TABLE IF NOT EXISTS schema_migrations ("
    "name TEXT PRIMARY KEY, applied_at TEXT DEFAULT CURRENT_TIMESTAMP)"
)
done = {row[0] for row in conn.execute("SELECT name FROM schema_migrations")}

files = sorted(f for f in os.listdir(MIGRATIONS_DIR) if f.endswith(".sql"))
applied_any = False
for name in files:
    if name in done:
        continue
    with open(os.path.join(MIGRATIONS_DIR, name), encoding="utf-8") as f:
        conn.executescript(f.read())
    conn.execute("INSERT INTO schema_migrations (name) VALUES (?)", (name,))
    conn.commit()
    print("Applied", name)
    applied_any = True

if not applied_any:
    print("Database is up to date.")
conn.close()