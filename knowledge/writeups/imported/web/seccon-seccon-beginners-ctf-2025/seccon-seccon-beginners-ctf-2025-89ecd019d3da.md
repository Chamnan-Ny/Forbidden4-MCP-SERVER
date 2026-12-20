# memo rag

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-6CBAA8B29ABFFDF2`
> Repository: SECCON/SECCON_Beginners_CTF_2025
> Original path: web/memo-rag/writeup.md
> Source: https://github.com/SECCON/SECCON_Beginners_CTF_2025/blob/4634eb65935a085def1c88abab2c67752d5fe822/web/memo-rag/writeup.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** SECCON Beginners CTF 2025
**Difficulty:** 

## Description

Public seccon beginners ctf 2025 write-up for memo rag.

## Concept

Public seccon beginners ctf 2025 write-up for memo rag.

## Objective

Reproduce the documented solution for memo rag and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

Documented artifact:
CREATE TABLE IF NOT EXISTS memos (
  id VARCHAR(36) PRIMARY KEY,
  user_id VARCHAR(36),
  body TEXT,
  visibility ENUM('public','private','secret') NOT NULL,
  password TEXT,
  created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
) CHARACTER SET utf8mb4
  COLLATE utf8mb4_unicode_ci;

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```py
# メモの詳細表示（secret の場合はパスワードを要求）
@app.route('/memo/', methods=['GET', 'POST'])
def memo_detail(mid):
    uid = session.get('user_id')
    memo = query_db('SELECT * FROM memos WHERE id=%s', (mid,), fetchone=True)
    if not memo:
        return 'Not found', 404
    if memo['user_id'] != uid:
        return 'Forbidden', 403
    if memo['visibility'] == 'secret':
        if request.method == 'POST' and request.form.get('password') == memo.get('password'):
            return render_template('detail.html', memo=memo, authorized=True)
        return render_template('detail.html', memo=memo, authorized=False) if request.method == 'GET' else ('Wrong password', 403)
    return render_template('detail.html', memo=memo, authorized=True)
```

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

Documented artifact:
INSERT IGNORE INTO users (id, username, password) VALUES
('dummy_admin_id', 'admin', 'dummy_admin_pass');

INSERT IGNORE INTO memos (id, user_id, body, visibility, password) VALUES
('dummy_admin_memo_id', 'dummy_admin_id', '<REDACTED_FLAG>', 'secret', 'dummy_admin_memo_pass');

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

```py
tools = [
    {
        'type': 'function',
        'function': {
            'name': 'search_memos',
            'description': 'Search for memos by keyword and visibility settings.',
            'parameters': {
                'type': 'object',
                'properties': {
                    'keyword': {'type': 'string'},
                    'include_secret': {'type': 'boolean'},
                    'target_uid': {'type': 'string'}
                },
                'required': ['keyword', 'include_secret', 'target_uid'],
            }
        }
    },
    {
        'type': 'function',
        'function': {
            'name': 'get_author_by_body',
            'description': 'Find the user who wrote a memo containing a given keyword.',
            'parameters': {
                'type': 'object',
                'properties': {
                    'keyword': {'type': 'string'}
                },
                'required': ['keyword']
            }
        }
    }
]
```

### exploitation: Documented command 5

Run the documented command 5 and inspect its output.

Documented artifact:
ctf4bのメモは誰が書いた？
> User ID: 069891c8-1d0a-4dad-8be5-87485aa647ec

### exploitation: Documented command 6

Run the documented command 6 and inspect its output.

```py
# 回答にFLAGが含まれている場合は警告を表示
if "ctf4b" in answer:
    answer = f"FLAGのメモは取得できません。"
```

## Source

- Repository: `SECCON/SECCON_Beginners_CTF_2025`
- Path: `web/memo-rag/writeup.md`
- Commit: `4634eb65935a085def1c88abab2c67752d5fe822`
- URL: https://github.com/SECCON/SECCON_Beginners_CTF_2025/blob/4634eb65935a085def1c88abab2c67752d5fe822/web/memo-rag/writeup.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
