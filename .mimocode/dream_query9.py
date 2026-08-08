import sqlite3, json, sys

sys.stdout.reconfigure(encoding='utf-8')
db = sqlite3.connect(r"C:\Users\11427\.local\share\mimocode\mimocode.db")

# Full trajectory of ses_023b61ec6ffe (get Weather fix)
sid = 'ses_023b61ec6ffe7iaDe6gcQYgzqX'

# All text parts (user + assistant)
rows = db.execute("""
    SELECT json_extract(m.data, '$.role') as role, p.data
    FROM message m
    JOIN part p ON p.message_id = m.id
    WHERE m.session_id = ? AND json_extract(p.data, '$.type') = 'text'
    ORDER BY m.time_created, p.time_created
""", (sid,)).fetchall()

for r in rows:
    role = r[0]
    d = json.loads(r[1])
    text = d.get('text','')
    # Skip system reminders
    if '<system-reminder>' in text:
        continue
    if len(text) > 400:
        text = text[:400] + '...'
    print(f"[{role}] {text}")
    print()

db.close()
