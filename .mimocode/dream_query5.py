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
    
    # Query returning (id, time_created, data) - data is column index 2
    user_msgs = db.execute(
        "SELECT m.id, m.time_created, m.data FROM message m WHERE m.session_id = ? AND json_extract(m.data, '$.role') = 'user' ORDER BY m.time_created",
        (sid,)
    ).fetchall()
    
    print(f"  User messages: {len(user_msgs)}")
    for i, m in enumerate(user_msgs):
        # m = (id, time_created, data_text)
        msg_data = json.loads(m[2])  # data is index 2
        # Get text parts for this message
        parts = db.execute(
            "SELECT data FROM part WHERE message_id = ?",
            (m[0],)
        ).fetchall()
        for p in parts:
            d = json.loads(p[0])
            if d.get('type') == 'text':
                text = d.get('text', '')
                if i == 0:
                    print(f"    [FIRST USER MSG] {text[:300]}")
                if any(kw in text.lower() for kw in keywords):
                    matched = [kw for kw in keywords if kw in text.lower()]
                    print(f"    [KEYWORD: {matched}] {text[:250]}")

db.close()
