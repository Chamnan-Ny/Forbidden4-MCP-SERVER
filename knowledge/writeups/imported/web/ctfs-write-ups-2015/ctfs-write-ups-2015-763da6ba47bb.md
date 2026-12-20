# CodeGate General CTF 2015: Owltube

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-7B75A9792A5CFA08`
> Repository: ctfs/write-ups-2015
> Original path: codegate-ctf-2015/web/owltube/README.md
> Source: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/codegate-ctf-2015/web/owltube/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `sql_injection`
**Platform:** Codegate CTF 2015
**Difficulty:** 

## Description

by stypr The database seemed to be truncated every 15 minutes or so, and you can find out that the 'admin' username is taken whenever the database gets truncated. The best possible case could be to try a sql injection based on the functionality of mongodb and python. By reading the index.py script given from the ctf, you can see that the script encrypts the auth param in the cookie with AES-CBC encryption, which is vulnerable to padding attacks. Moreover, if we think about the code user = g.db.users.find_one(get_cookie()) and the outline of how mongodb works, we can actually remove the password parameter and let the cookie have the username only in it. The example is desribed as shown in bel

## Concept

by stypr The database seemed to be truncated every 15 minutes or so, and you can find out that the 'admin' username is taken whenever the database gets truncated. The best possible case could be to try a sql injection based on the functionality of mongodb and python. By reading the index.py script given from the ctf, you can see that the script encrypts the auth param in the cookie with AES-CBC encryption, which is vulnerable to padding attacks. Moreover, if we think about the code user = g.db.users.find_one(get_cookie()) and the outline of how mongodb works, we can actually remove the password parameter and let the cookie have the username only in it. The example is desribed as shown in bel

## Objective

Reproduce the documented solution for CodeGate General CTF 2015: Owltube and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up
- Write-up (command 2)

## Tools

python

## Phases

### analysis: Write-up

by stypr The database seemed to be truncated every 15 minutes or so, and you can find out that the 'admin' username is taken whenever the database gets truncated. The best possible case could be to try a sql injection based on the functionality of mongodb and python. By reading the index.py script given from the ctf, you can see that the script encrypts the auth param in the cookie with AES-CBC encryption, which is vulnerable to padding attacks. Moreover, if we think about the code user = g.db.u

```bash
python: {"u":"username", "pw":"stypr"}
mongodb: SELECT * FROM (unknown) WHERE u='username' and pw='stypr'

python: {"u":"username"}
mongodb: SELECT * FROM (unknown) WHERE u='username'
```

**Expected:** shown in below: Based on the things we kept in our mind, we just need to make the auth cookie to have {"u":"admin"}\x03\x03\x03 as the plaintext, in order to be authenticated as admin.

### analysis: Write-up (command 2)

by stypr The database seemed to be truncated every 15 minutes or so, and you can find out that the 'admin' username is taken whenever the database gets truncated. The best possible case could be to try a sql injection based on the functionality of mongodb and python. By reading the index.py script given from the ctf, you can see that the script encrypts the auth param in the cookie with AES-CBC encryption, which is vulnerable to padding attacks. Moreover, if we think about the code user = g.db.u

Documented artifact:
- cbc padding vulnerability
    $ python
    ... (stripped - it does "plaintext xor iv xor fake_text" to create a fake iv) ...
    >>> print(base64.b64encode(malformed_iv+original_data))
        2zSNdk462MFkrqqwXK1Uut9d81nyZ7RGbV2q7PDX4uo=

- setting up the cookie (put this on a javascript console)
    document.cookie="auth=2zSNdk462MFkrqqwXK1Uut9d81nyZ7RGbV2q7PDX4uo;"

- the http response
    Logged in as admin 
    ...
    1THIS IS THE KEY

**Expected:** shown in below: Based on the things we kept in our mind, we just need to make the auth cookie to have {"u":"admin"}\x03\x03\x03 as the plaintext, in order to be authenticated as admin.

## Source

- Repository: `ctfs/write-ups-2015`
- Path: `codegate-ctf-2015/web/owltube/README.md`
- Commit: `172d7cf5cfc238804e127e299868365bec1c19ee`
- URL: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/codegate-ctf-2015/web/owltube/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
