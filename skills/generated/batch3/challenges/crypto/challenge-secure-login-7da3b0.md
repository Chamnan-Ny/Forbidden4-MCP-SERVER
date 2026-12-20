---
id: challenge-secure-login-7da3b0
name: secure-login
description: We get the code of a webpage. we have to login as admin to gain the flag from the webpage-ip/flag directory
category: crypto
triggers: [secure-login, aes, dbh 2023 qualifiers]
tools: [python]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: gh05t-1337-ctf-writeups-8bd1a8178b6a
source_type: challenge
version: 1.0.0
level: technique
depends_on: [crypto-category-overview]
references: [skill:crypto-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# secure-login

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `gh05t-1337-ctf-writeups-8bd1a8178b6a.json` (`TECH-372457FCE192AC5C`)
**Source validation:** `imported`

## When to use

- secure-login
- aes
- DBH 2023 Qualifiers

## Steps

### 1. Solution

Using the same nonce (IV, initialization vector) twice in AES-GCM is a bad idea. See: https://crypto.stackexchange.com/questions/26790/how-bad-it-is-using-the-same-iv-twice-with-aes-gcm By inspecting app.py we see, that AES-GCM is used, to generate a token that is then saved into a cookie. this token is also used in get_user, to get the users name and output the users flag on /flag. So we need to generate a cookie that makes get_user return admin. Let's take a look at gen_token: Let's now take a

```python
def gen_token(user):
    cipher = AES.new(key=KEY, mode=AES.MODE_GCM)
    ciphertext = cipher.encrypt(user.username.encode())
    return base64.b64encode(cipher.nonce + ciphertext).decode()
```

**Expected:** we see, that AES-GCM is used, to generate a token that is then saved into a cookie.

### 2. Solution (command 2)

Using the same nonce (IV, initialization vector) twice in AES-GCM is a bad idea. See: https://crypto.stackexchange.com/questions/26790/how-bad-it-is-using-the-same-iv-twice-with-aes-gcm By inspecting app.py we see, that AES-GCM is used, to generate a token that is then saved into a cookie. this token is also used in get_user, to get the users name and output the users flag on /flag. So we need to generate a cookie that makes get_user return admin. Let's take a look at gen_token: Let's now take a

```python
def get_user():
    if 'user' not in request.cookies:
        return None
    ciphertext = base64.b64decode(request.cookies['user'].encode())
    cipher = AES.new(key=KEY, mode=AES.MODE_GCM, nonce=ciphertext[:16])
    user = cipher.decrypt(ciphertext[16:])
    return users[user.decode()]
```

**Expected:** we see, that AES-GCM is used, to generate a token that is then saved into a cookie.

## Placeholders to review

`KEY`, `MODE_GCM`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
