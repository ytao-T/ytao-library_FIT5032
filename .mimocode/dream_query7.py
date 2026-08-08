import sqlite3, json, sys

sys.stdout.reconfigure(encoding='utf-8')
db = sqlite3.connect(r"C:\Users\11427\.local\share\mimocode\mimocode.db")

# Check ses_05c6d8e23ffe (AddBookView suggestion)
sid = 'ses_05c6d8e23ffe5FfAyLIRFDOZ2Z'

# User messages
rows = db.execute("""
    SELECT p.data FROM message m
    JOIN part p ON p.message_id = m.id
    WHERE m.session_id = ? AND json_extract(m.data, '$.role') = 'user' AND json_extract(p.data, '$.type') = 'text'
    ORDER BY m.time_created, p.time_created
""", (sid,)).fetchall()

for r in rows:
    d = json.loads(r[0])
    print(f"USER: {d.get('text','')[:300]}")
    print()

# Assistant text parts
rows = db.execute("""
    SELECT p.data FROM message m
    JOIN part p ON p.message_id = m.id
    WHERE m.session_id = ? AND json_extract(m.data, '$.role') = 'assistant' AND json_extract(p.data, '$.type') = 'text'
    ORDER BY m.time_created, p.time_created
""", (sid,)).fetchall()

for r in rows:
    d = json.loads(r[0])
    text = d.get('text','')
    print(f"ASST: {text[:500]}")
    print("---")

db.close()
