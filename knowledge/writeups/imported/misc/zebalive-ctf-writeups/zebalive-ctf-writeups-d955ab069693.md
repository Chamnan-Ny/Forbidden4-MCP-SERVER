# Rewritten History

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-44AEE6517D8591B4`
> Repository: ZebaLive/ctf-writeups
> Original path: docs/2025/martina-ctf/misc/rewritten-history/writeup.md
> Source: https://github.com/ZebaLive/ctf-writeups/blob/dbf15d82f8ec91bab6a2e1198691d8cfe38a7516/docs/2025/martina-ctf/misc/rewritten-history/writeup.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

You can get the flag for free on this challenge! Project is licenced under GNU LGPLv3, so source code must be provided :)

## Concept

Reproduce the documented solution for Rewritten History and recover the flag.

## Objective

Reproduce the documented solution for Rewritten History and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 2/2 snippets parsed; none executed.

## Indicators

- Initial Exploration
- Extracting the Flag

## Tools

python, strings, git

## Phases

### analysis: Initial Exploration

First, I extracted the archive and looked at what we had: I found: A .git/ directory (this is key!) main.py - A Python HTTP server static/ - Static web files Immediate thought: The challenge name is "Rewritten History" and there's a Git repo. This has to be about Git history manipulation. Let me look at the main code: So there's a /api/flag endpoint that returns the flag from an environment variable. But we don't have access to that environment variable—we only have the source code. Key insight:

```python
import http.server
import os

PORT = 80
FLAG = os.environ.get("FLAG")

# ... server code ...

class Handler(http.server.SimpleHTTPRequestHandler):
    def do_GET(self):
        if self.path.startswith("/api/"):
            # ...
            if api_route == "flag":
                if not FLAG:
                    self.send_response(500)
                    self.end_headers()
                    self.wfile.write(b'{"error": "FLAG not set"}')
                    return

                self.send_response(200)
                self.send_header("Content-type", "application/json")
                self.end_headers()
                self.wfile.write(b'{"flag": "' + FLAG.encode() + b'"}')
                return
```

**Expected:** returns the flag from an environment variable.

### flag_recovery: Extracting the Flag

Now I just needed to look at what was in that original commit: The commit showed this code: Perfect! The flag was stored as a byte array and then XOR-encoded. The developer probably thought removing this commit would hide the flag, but the reflog preserved it. All I had to do was run the decoding logic: Flag captured!

```python
PORT = 8000
FLAG = [b for b in b"`strings`_proofed_xxp"]
FLAG_XOR = [45, 48, 32, 52, 91, 91, 28, 20, 9, 43, 47, 25, 1, 95, 17, 22, 59, 107, 20, 20, 13]
for i in range(len(FLAG_XOR)):
    FLAG[i] = FLAG_XOR[i % len(FLAG_XOR)] ^ FLAG[i]

print("FLAG:", bytes(FLAG).decode())
```

**Expected:** showed this code: Perfect! The flag was stored as a byte array and then XOR-encoded.

## Lessons Learned

- git commit --amend
- git rebase
- git reset

## Source

- Repository: `ZebaLive/ctf-writeups`
- Path: `docs/2025/martina-ctf/misc/rewritten-history/writeup.md`
- Commit: `dbf15d82f8ec91bab6a2e1198691d8cfe38a7516`
- URL: https://github.com/ZebaLive/ctf-writeups/blob/dbf15d82f8ec91bab6a2e1198691d8cfe38a7516/docs/2025/martina-ctf/misc/rewritten-history/writeup.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
