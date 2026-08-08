import sqlite3, json, sys

sys.stdout.reconfigure(encoding='utf-8')
db = sqlite3.connect(r"C:\Users\11427\.local\share\mimocode\mimocode.db")

# Check message schema
cols = db.execute("PRAGMA table_info(message)").fetchall()
print("Message columns:", [(c[1], c[2]) for c in cols])

# Check a sample message
row = db.execute("SELECT * FROM message LIMIT 1").fetchone()
if row:
    for i, c in enumerate(cols):
        val = str(row[i])[:100] if row[i] else 'NULL'
        print(f"  {c[1]}: {val}")

db.close()
