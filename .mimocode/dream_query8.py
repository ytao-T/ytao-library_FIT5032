import sqlite3, json, sys

sys.stdout.reconfigure(encoding='utf-8')
db = sqlite3.connect(r"C:\Users\11427\.local\share\mimocode\mimocode.db")

older_sessions = [
    'ses_07b425727ffe5D0wkNYSBsr3em',
    'ses_07b81d7f8ffeOoWxkehsglXsMW',
    'ses_07b8d35b1ffe5VMPZMxHoTmrfm',
]

for sid in older_sessions:
    # Get first user message
    row = db.execute("""
        SELECT p.data FROM message m
        JOIN part p ON p.message_id = m.id
        WHERE m.session_id = ? AND json_extract(m.data, '$.role') = 'user' AND json_extract(p.data, '$.type') = 'text'
        ORDER BY m.time_created
        LIMIT 1
    """, (sid,)).fetchone()
    
    first_text = ''
    if row:
        d = json.loads(row[0])
        first_text = d.get('text','')[:200]
    
    # Count messages
    msg_count = db.execute("SELECT COUNT(*) FROM message WHERE session_id = ?", (sid,)).fetchone()[0]
    
    # Check for writes/edits
    writes = db.execute("""
        SELECT json_extract(p.data, '$.tool') as tool, json_extract(p.data, '$.state.input.file_path') as fp
        FROM message m
        JOIN part p ON p.message_id = m.id
        WHERE m.session_id = ? AND json_extract(m.data, '$.role') = 'assistant' AND json_extract(p.data, '$.type') = 'tool'
          AND json_extract(p.data, '$.tool') IN ('write', 'edit')
        ORDER BY m.time_created
    """, (sid,)).fetchall()
    
    print(f"{sid}: {msg_count} msgs | first: {first_text[:120]}")
    for w in writes:
        print(f"  [{w[0]}] {w[1]}")
    print()

db.close()
