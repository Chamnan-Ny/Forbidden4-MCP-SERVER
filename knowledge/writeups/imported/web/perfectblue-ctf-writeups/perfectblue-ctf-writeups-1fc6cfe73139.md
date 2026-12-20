# Hack into Skynet

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-1B744A4694B60542`
> Repository: perfectblue/ctf-writeups
> Original path: 2022/realworld-ctf-2022/hack_into_skynet/README.md
> Source: https://github.com/perfectblue/ctf-writeups/blob/db9b964bf35c210567ea508383e91a9c423adaee/2022/realworld-ctf-2022/hack_into_skynet/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `sql_injection`
**Platform:** 2022
**Difficulty:** 

## Description

Hack into skynet to save the world, which way do you prefer? Note: Skynet is a blackbox detection engine which is not provided. But you don't have to guess. Note2: Scanner or sqlmap NOT REQUIRED to solve this challenge, please do not use scanners.

## Concept

Hack into skynet to save the world, which way do you prefer? Note: Skynet is a blackbox detection engine which is not provided. But you don't have to guess. Note2: Scanner or sqlmap NOT REQUIRED to solve this challenge, please do not use scanners.

## Objective

Reproduce the documented solution for Hack into Skynet and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up
- Write-up (command 2)

## Tools

sqlmap, python

## Phases

### analysis: Write-up

We are given server.py, which is running a Flask web server. There is a potential vulnerable service in query_kill_time, but we have to login first. When we provide an empty string as username with arbitrary password, we can make name == username to true, and login successfully. The second part is SQL Injection. However, there is a WAF Skynet filtering our requests. We encode our payload into multipart/form-data, and get SQLi executed. We can simply use union to fetch data. The rest is to find t

```python
def query_login_attempt():
    username = flask.request.form.get('username', '')
    password = <REDACTED_SECRET>'password', '')
    if not username and not password:
        <REDACTED_SECRET> False

    sql = ("SELECT id, account"
           "  FROM target_credentials"
           "  WHERE password = '{}'").format(hashlib.md5(password.encode()).hexdigest())
    user = sql_exec(sql)
    name = user[0][1] if user and user[0] and user[0][1] else ''
    return name == username
```

### analysis: Write-up (command 2)

We are given server.py, which is running a Flask web server. There is a potential vulnerable service in query_kill_time, but we have to login first. When we provide an empty string as username with arbitrary password, we can make name == username to true, and login successfully. The second part is SQL Injection. However, there is a WAF Skynet filtering our requests. We encode our payload into multipart/form-data, and get SQLi executed. We can simply use union to fetch data. The rest is to find t

```python
def query_kill_time():
    name = flask.request.form.get('name', '')
    if not name:
        return None

    sql = ("SELECT name, born"
           "  FROM target"
           "  WHERE age > 0"
           "    AND name = '{}'").format(name)
    nb = sql_exec(sql)
    if not nb:
        return None
    return '{}: {}'.format(*nb[0])
```

## Source

- Repository: `perfectblue/ctf-writeups`
- Path: `2022/realworld-ctf-2022/hack_into_skynet/README.md`
- Commit: `db9b964bf35c210567ea508383e91a9c423adaee`
- URL: https://github.com/perfectblue/ctf-writeups/blob/db9b964bf35c210567ea508383e91a9c423adaee/2022/realworld-ctf-2022/hack_into_skynet/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
