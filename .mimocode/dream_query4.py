import sqlite3, json, sys

sys.stdout.reconfigure(encoding='utf-8')
db = sqlite3.connect(r"C:\Users\11427\.local\share\mimocode\mimocode.db")

target_sessions = [
    'ses_023b61ec6ffe7iaDe6gcQYgzqX',
    'ses_05c53d1f9ffeieBhGl3Q4VJLq1',
    'ses_05c6d8e23ffe5FfAyLIRFDOZ2Z',
    'ses_07b873d76ffeJx2jBf3Q9xKGZY',
]

keywords = ['always', 'never', 'remember', 'rule', 'decision', 'decided', 'tradeoff', 'reason', 'repeat', 'again', 'every time', 'workflow']

for sid in target_sessions:
    print(f"\n{'='*60}")
    print(f"SESSION: {sid}")
    
    # Get all user messages with their text parts
    user_msgs = db.execute(
        "SELECT m.id, m.time_created, m.data FROM message m WHERE m.session_id = ? AND json_extract(m.data, '$.role') = 'user' ORDER BY m.time_created",
        (sid,)
    ).fetchall()
    
    print(f"  User messages: {len(user_msgs)}")
    for m in user_msgs:
        msg_data = json.loads(m[1])
        # Get text parts
        parts = db.execute(
            "SELECT data FROM part WHERE message_id = ?",
            (m[0],)
        ).fetchall()
        for p in parts:
            d = json.loads(p[0])
            if d.get('type') == 'text':
                text = d.get('text', '')
                # Print first user message (the initial request)
                if m == user_msgs[0]:
                    print(f"    [FIRST] {text[:300]}")
                # Look for keywords
                if any(kw in text.lower() for kw in keywords):
                    print(f"    [KEYWORD: {[kw for kw in keywords if kw in text.lower()]}] {text[:250]}")
            elif d.get('type') == 'tool' and d.get('tool') == 'checkpoint':
                pass  # skip

db.close()
