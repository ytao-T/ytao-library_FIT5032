import sqlite3, json, sys

sys.stdout.reconfigure(encoding='utf-8')
db = sqlite3.connect(r"C:\Users\11427\.local\share\mimocode\mimocode.db")

# Sessions: ses_023b61ec6ffe (get Weather), ses_05c53d1f9ffe (push week-8.1), ses_05c6d8e23ffe (AddBookView), ses_07b873d76ffe (admin badge)
target_sessions = [
    'ses_023b61ec6ffe7iaDe6gcQYgzqX',
    'ses_05c53d1f9ffeieBhGl3Q4VJLq1',
    'ses_05c6d8e23ffe5FfAyLIRFDOZ2Z',
    'ses_07b873d76ffeJx2jBf3Q9xKGZY',
]

for sid in target_sessions:
    print(f"\n{'='*60}")
    print(f"SESSION: {sid}")
    
    # Get user messages
    user_msgs = db.execute(
        "SELECT id, time_created FROM message WHERE session_id = ? AND json_extract(data, '$.role') = 'user' ORDER BY time_created",
        (sid,)
    ).fetchall()
    
    print(f"  User messages: {len(user_msgs)}")
    for m in user_msgs:
        # Get text parts for this message
        parts = db.execute(
            "SELECT data FROM part WHERE message_id = ? AND json_extract(data, '$.type') = 'text'",
            (m[0],)
        ).fetchall()
        for p in parts:
            d = json.loads(p[0])
            text = d.get('text', '')
            # Look for keywords
            if any(kw in text.lower() for kw in ['always', 'never', 'remember', 'rule', 'decision', 'decided', 'tradeoff', 'reason', 'repeat', 'again', 'every time', 'workflow']):
                print(f"    [KEYWORD HIT] {text[:200]}")
    
    # Get assistant messages with tool calls - look for bash errors and write/edit
    asst_msgs = db.execute(
        "SELECT id, time_created FROM message WHERE session_id = ? AND json_extract(data, '$.role') = 'assistant' ORDER BY time_created",
        (sid,)
    ).fetchall()
    print(f"  Assistant messages: {len(asst_msgs)}")
    
    # Check for tool results with errors
    for m in asst_msgs[-5:]:  # last 5 assistant messages
        parts = db.execute(
            "SELECT data FROM part WHERE message_id = ?",
            (m[0],)
        ).fetchall()
        for p in parts:
            d = json.loads(p[0])
            if d.get('type') == 'tool' and d.get('tool') == 'bash':
                output = d.get('state', {}).get('output', '')
                if 'error' in output.lower() or 'failed' in output.lower():
                    print(f"    [BASH ERROR] {output[:200]}")

db.close()
