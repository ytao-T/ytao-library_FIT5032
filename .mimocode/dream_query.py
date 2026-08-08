import sqlite3, json, sys

sys.stdout.reconfigure(encoding='utf-8')
db = sqlite3.connect(r"C:\Users\11427\.local\share\mimocode\mimocode.db")

# List recent sessions
rows = db.execute("SELECT id, project_id, title, directory, time_created FROM session ORDER BY time_created DESC LIMIT 20").fetchall()
print(f"\nFound {len(rows)} sessions:")
for r in rows:
    print(f"  {r[0]} | pid={str(r[1])[:20]} | {str(r[2])[:60]} | dir={str(r[3])[:60]} | {r[4]}")

# Now find sessions matching NoMash directory
print("\n--- NoMash sessions ---")
rows = db.execute("SELECT id, project_id, title, directory, time_created FROM session WHERE directory LIKE '%NoMash%' ORDER BY time_created DESC").fetchall()
for r in rows:
    print(f"  {r[0]} | pid={str(r[1])[:20]} | {str(r[2])[:60]} | dir={str(r[3])[:60]} | {r[4]}")

# Also look at project table
print("\n--- Projects ---")
rows = db.execute("SELECT id, title FROM project").fetchall()
for r in rows:
    print(f"  {r[0]} | {str(r[1])[:60]}")

# Check message table schema
print("\n--- Message columns ---")
cols = db.execute("PRAGMA table_info(message)").fetchall()
print([(c[1], c[2]) for c in cols])

print("\n--- Part columns ---")
cols = db.execute("PRAGMA table_info(part)").fetchall()
print([(c[1], c[2]) for c in cols])

db.close()
