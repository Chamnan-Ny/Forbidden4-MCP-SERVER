# secure-login

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-372457FCE192AC5C`
> Repository: Gh05t-1337/CTF-Writeups
> Original path: DBH2023-Qualifiers/secure-login/Readme.md
> Source: https://github.com/Gh05t-1337/CTF-Writeups/blob/4c43d13e2c10e47ae4cdd4ca1d67f3a973209ec3/DBH2023-Qualifiers/secure-login/Readme.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `aes`
**Platform:** DBH 2023 Qualifiers
**Difficulty:** 

## Description

We get the code of a webpage. we have to login as admin to gain the flag from the webpage-ip/flag directory

## Concept

We get the code of a webpage. we have to login as admin to gain the flag from the webpage-ip/flag directory

## Objective

Reproduce the documented solution for secure-login and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution
- Solution (command 2)

## Tools

python

## Phases

### exploitation: Solution

Using the same nonce (IV, initialization vector) twice in AES-GCM is a bad idea. See: https://crypto.stackexchange.com/questions/26790/how-bad-it-is-using-the-same-iv-twice-with-aes-gcm By inspecting app.py we see, that AES-GCM is used, to generate a token that is then saved into a cookie. this token is also used in get_user, to get the users name and output the users flag on /flag. So we need to generate a cookie that makes get_user return admin. Let's take a look at gen_token: Let's now take a

```python
def gen_token(user):
    cipher = AES.new(key=KEY, mode=AES.MODE_GCM)
    ciphertext = cipher.encrypt(user.username.encode())
    return base64.b64encode(cipher.nonce + ciphertext).decode()
```

**Expected:** we see, that AES-GCM is used, to generate a token that is then saved into a cookie.

### exploitation: Solution (command 2)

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

## Source

- Repository: `Gh05t-1337/CTF-Writeups`
- Path: `DBH2023-Qualifiers/secure-login/Readme.md`
- Commit: `4c43d13e2c10e47ae4cdd4ca1d67f3a973209ec3`
- URL: https://github.com/Gh05t-1337/CTF-Writeups/blob/4c43d13e2c10e47ae4cdd4ca1d67f3a973209ec3/DBH2023-Qualifiers/secure-login/Readme.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
