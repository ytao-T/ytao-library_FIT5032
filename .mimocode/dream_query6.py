import sqlite3, json, sys

sys.stdout.reconfigure(encoding='utf-8')
db = sqlite3.connect(r"C:\Users\11427\.local\share\mimocode\mimocode.db")

# Focus on ses_023b61ec6ffe (get Weather) - most recent non-dream session
sid = 'ses_023b61ec6ffe7iaDe6gcQYgzqX'

# Get all assistant tool calls
rows = db.execute("""
    SELECT m.id, m.agent_id, p.data
    FROM message m
    JOIN part p ON p.message_id = m.id
    WHERE m.session_id = ?
      AND json_extract(m.data, '$.role') = 'assistant'
      AND json_extract(p.data, '$.type') = 'tool'
    ORDER BY m.time_created, p.time_created
""", (sid,)).fetchall()

print(f"Tool calls in {sid}: {len(rows)}")
for r in rows:
    d = json.loads(r[2])
    tool = d.get('tool', '')
    state = d.get('state', {})
    inp = state.get('input', {})
    out = state.get('output', '')
    
    if tool in ('write', 'edit'):
        fp = inp.get('file_path', '')
        print(f"  [{tool}] {fp}")
    elif tool == 'bash':
        cmd = inp.get('command', '')[:120]
        if 'error' in (out or '').lower()[:200] or 'fail' in (out or '').lower()[:200]:
            print(f"  [BASH ERROR] cmd={cmd[:100]} | out={(out or '')[:200]}")
    elif tool == 'read':
        fp = inp.get('file_path', '')[:80]
    elif tool == 'glob':
        pat = inp.get('pattern', '')[:80]
    elif tool == 'grep':
        pat = inp.get('pattern', '')[:80]

# Also check for text responses containing "error" or key decisions
print("\n--- Assistant text parts with decisions/errors ---")
rows = db.execute("""
    SELECT m.id, p.data
    FROM message m
    JOIN part p ON p.message_id = m.id
    WHERE m.session_id = ?
      AND json_extract(m.data, '$.role') = 'assistant'
      AND json_extract(p.data, '$.type') = 'text'
    ORDER BY m.time_created, p.time_created
""", (sid,)).fetchall()

for r in rows:
    d = json.loads(r[1])
    text = d.get('text', '')
    lower = text.lower()
    if any(kw in lower for kw in ['error', 'fail', 'decision', 'because', 'tradeoff', 'reason is', 'architecture']):
        # Find relevant section
        for kw in ['error', 'fail', 'decision', 'because', 'tradeoff', 'architecture']:
            idx = lower.find(kw)
            if idx >= 0:
                snippet = text[max(0,idx-30):idx+200]
                print(f"  [{kw}] {snippet[:230]}")
                break

db.close()
