# PhantomPass - Hacktheon 2026 CTF Writeup

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-5F04992A105798F9`
> Repository: Ochk0/hacktheon_phantom_revenge_ctf
> Original path: phantom_previous_writeup.md
> Source: https://github.com/Ochk0/hacktheon_phantom_revenge_ctf/blob/5b4189de757c1df0746609571b6b19948561aee6/phantom_previous_writeup.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** Hacktheon Phantom Revenge CTF
**Difficulty:** 

## Description

Passkey-only workspace with cross-domain SSO. Can you access the admin's vault? The server resets every hour on the hour. We're given a Flask + WebAuthn application with: Passkey-only authentication (no passwords) A /vault endpoint that returns the flag if you authenticate as admin with the correct vault_token A bot that registers as admin and visits URLs submitted to it A post system with DOMPurify sanitization and CSP nonces

## Concept

Passkey-only workspace with cross-domain SSO. Can you access the admin's vault? The server resets every hour on the hour. We're given a Flask + WebAuthn application with: Passkey-only authentication (no passwords) A /vault endpoint that returns the flag if you authenticate as admin with the correct vault_token A bot that registers as admin and visits URLs submitted to it A post system with DOMPurify sanitization and CSP nonces

## Objective

Reproduce the documented solution for PhantomPass - Hacktheon 2026 CTF Writeup and recover the flag.

## Prerequisites

- Install: pip install requests cbor2 cryptography

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Server Reset Lifecycle
- Vulnerability: Registration Race Condition
- Running
- Flag

## Tools

python, radare2

## Phases

### analysis: Server Reset Lifecycle

Every hour on the hour, the containers restart. The entrypoint script runs: Then gunicorn starts, then Caddy, then the bot. The bot: 1. Launches Chromium with a virtual WebAuthn authenticator 2. Navigates to the app's index page 3. Fills in "admin" and clicks Register 4. Waits for the WebAuthn ceremony to complete 5. Captures the credential + session cookies 6. Starts processing the visitor queue Key observation: Between the app accepting requests and the bot completing registration, there is a

```python
# entrypoint.sh (paraphrased)
DELETE FROM creds WHERE uid IN (SELECT id FROM users WHERE name='admin');
DELETE FROM posts WHERE uid IN (SELECT id FROM users WHERE name='admin');
DELETE FROM users WHERE name='admin';
```

### analysis: Vulnerability: Registration Race Condition

The /api/register/begin endpoint creates a user and sets the session before credentials are added: During the race window after reset: 1. admin doesn't exist yet (entrypoint deleted it) 2. Our request to /api/register/begin with username: "admin" creates the admin user 3. We complete registration with our own software WebAuthn credential 4. We now are admin with credentials we control The bot arrives later, finds admin already exists with creds, and fails (409).

```python
@app.route("/api/register/begin", methods=["POST"])
def reg_begin():
    name = request.json.get("username", "")
    cur.execute("SELECT id FROM users WHERE name = %s", (name,))
    row = cur.fetchone()
    if row:
        cur.execute("SELECT 1 FROM creds WHERE uid = %s", (row[0],))
        if cur.fetchone():
            return jsonify(error="exists"), 409  # has creds already
        uid = row[0]
    else:
        cur.execute("INSERT INTO users (name, vault_token) VALUES (%s, %s) RETURNING id",
                    (name, secrets.token_hex(32)))
        uid = cur.fetchone()[0]
        db.commit()
    session["reg_uid"] = uid
    session["uid"] = uid          # <-- logged in immediately!
    opts = generate_registration_options(...)
    ...
```

### analysis: Running

For best results, run from a VPS geographically near the target.

```bash
pip install requests cbor2 cryptography

# Start 1-2 minutes before the hour mark
python3 solve.py https://TARGET.sslip.io 20 300
```

### flag_recovery: Flag

""" PhantomPass CTF Solver ====================== Race condition: register as "admin" during the server reset window, then complete the vault flow with a software WebAuthn authenticator. Usage: pip install requests cbor2 cryptography python3 solve.py [threads] [duration_secs] Start 1-2 minutes BEFORE the hourly reset for best results. For lowest latency, run from a VPS near the target. """ import sys, os, json, hashlib, struct, time, secrets, threading from concurrent.futures import ThreadPoolEx

Documented artifact:
<REDACTED_FLAG>

## Source

- Repository: `Ochk0/hacktheon_phantom_revenge_ctf`
- Path: `phantom_previous_writeup.md`
- Commit: `5b4189de757c1df0746609571b6b19948561aee6`
- URL: https://github.com/Ochk0/hacktheon_phantom_revenge_ctf/blob/5b4189de757c1df0746609571b6b19948561aee6/phantom_previous_writeup.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
