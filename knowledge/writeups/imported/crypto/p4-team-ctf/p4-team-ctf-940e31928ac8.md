# USSH (crypto, 31 solved, 138p)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-294125EFE61FAF6A`
> Repository: p4-team/ctf
> Original path: 2018-07-21-ctfzone-quals/crypto_ussh/README.md
> Source: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2018-07-21-ctfzone-quals/crypto_ussh/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `xor`
**Platform:** 2018 07 21 Ctfzone Quals
**Difficulty:** 

## Description

Public 2018 07 21 ctfzone quals write-up for USSH (crypto, 31 solved, 138p).

## Concept

Public 2018 07 21 ctfzone quals write-up for USSH (crypto, 31 solved, 138p).

## Objective

Reproduce the documented solution for USSH (crypto, 31 solved, 138p) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Tools

netcat, python

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

**Expected:** We've developed a new restricted shell. It also allows to manage user access more securely. 
Let's try it nc crypto-01.v7frkwrfyhsjtbpfcppnu.ctfz.one 1337

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

**Expected:** abcd@crypto: $ help
Avaliable commands: ls, cat, id, session, help, exit

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

**Expected:** abcd@crypto: $ id
uid=3(regular) gid=3(regular) groups=3(regular)

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

Documented artifact:
abcd@crypto: $ session --get
avRMXhMPfzzwhK5WDJhE7w==:EP2QRrs0I0y9H3Zzen2V1t7cMPGxjIQGVZ/Y+STDo6M=

### exploitation: Documented command 5

Run the documented command 5 and inspect its output.

```python
url = 'crypto-01.v7frkwrfyhsjtbpfcppnu.ctfz.one'
    s = nc(url, 1337)
    s.recv(9999)
    login = 'a' * 7
    send(s, login)
    receive_until_match(s, '\$ ')
    send(s, 'session --get')
    session = receive_until(s, "\n")[:-1]
    print(session)
    receive_until_match(s, '\$ ')
    iv, ct = map(base64.b64decode, session.split(":"))
    iv = xor_string(iv, "".join(map(chr, [0, 0, 0, 0, 0, 0, 0, 0, 0, 2, 0, 0, 0, 0, 0, 0])))
    new_session = base64.b64encode(iv) + ":" + base64.b64encode(ct)
    send(s, 'session --set ' + new_session)
    result = receive_until_match(s, '\$ ')
    print(result)
```

### exploitation: Documented command 6

Run the documented command 6 and inspect its output.

**Expected:** caaaaaa@crypto: $

## Source

- Repository: `p4-team/ctf`
- Path: `2018-07-21-ctfzone-quals/crypto_ussh/README.md`
- Commit: `d7862e2c995fb04599a71f601d3fdababf52934b`
- URL: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2018-07-21-ctfzone-quals/crypto_ussh/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
