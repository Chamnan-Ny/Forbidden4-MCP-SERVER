# shortcut

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-D9FFABDF78EF73B0`
> Repository: Dvd848/CTFs
> Original path: 2025_BSidesTLV/shortcut.md
> Source: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2025_BSidesTLV/shortcut.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** 2025 BSidesTLV
**Difficulty:** 

## Description

Login to get the flag :) Take some shortcuts if you find them.

## Concept

Login to get the flag :) Take some shortcuts if you find them.

## Objective

Reproduce the documented solution for shortcut and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution
- Solution (command 2)
- Solution (command 3)

## Tools

curl, python

## Phases

### exploitation: Solution

The server exposes a /login endpoint that requires four parameters: user, pass, cmd and api_version. Authentication is done using the following code: This function uses bcrypt to check the password correctness: bcrypt is a password-hashing function designed by Niels Provos and David Mazières. It is based on the Blowfish cipher and presented at USENIX in 1999. Besides incorporating a salt to protect against rainbow table attacks, bcrypt is an adaptive function: over time, the iteration count can

```python
def auth(params):
    salt = bcrypt.gensalt(rounds=12)
    version = str(params["api_version"]).encode()
    expected = bcrypt.hashpw(version + b"admin" + PASSWORD.encode(), salt)
    received = bcrypt.hashpw(version + params["user"].encode() + params["pass"].encode(), salt)
    return expected == received
```

### exploitation: Solution (command 2)

The server exposes a /login endpoint that requires four parameters: user, pass, cmd and api_version. Authentication is done using the following code: This function uses bcrypt to check the password correctness: bcrypt is a password-hashing function designed by Niels Provos and David Mazières. It is based on the Blowfish cipher and presented at USENIX in 1999. Besides incorporating a salt to protect against rainbow table attacks, bcrypt is an adaptive function: over time, the iteration count can

```python
def validate_params(params):
    if any([x not in params for x in ["user", "pass", "cmd", "api_version"]]):
        return False

    if params["cmd"] != "get_flag": # only one command is supported right now
        return False
    if len(params["api_version"]) != 1: # version is only one char
        return False
    return True
```

### exploitation: Solution (command 3)

The server exposes a /login endpoint that requires four parameters: user, pass, cmd and api_version. Authentication is done using the following code: This function uses bcrypt to check the password correctness: bcrypt is a password-hashing function designed by Niels Provos and David Mazières. It is based on the Blowfish cipher and presented at USENIX in 1999. Besides incorporating a salt to protect against rainbow table attacks, bcrypt is an adaptive function: over time, the iteration count can

```bash
┌──(user@kali3)-[/media/sf_CTFs/bsides/shortcut]
└─$ curl -X POST https://bstlv25-shortcut.chals.io/login \
  -H "Content-Type: application/json" \
  -d '{
        "api_version": ["AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA"],
        "user": "admin",
        "pass": "",
        "cmd": "get_flag"
      }'
<REDACTED_FLAG>
```

## Source

- Repository: `Dvd848/CTFs`
- Path: `2025_BSidesTLV/shortcut.md`
- Commit: `eaad41f2cb9679fd9be8ce6ab36018ec48008228`
- URL: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2025_BSidesTLV/shortcut.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
