# Duckprint (Web, 100pts)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-BD8CA7727535B83C`
> Repository: bl4de/ctf
> Original path: 2016/TUCTF_2016/Duck_Print_Web100/README.md
> Source: https://github.com/bl4de/ctf/blob/7e48b1a697a898ac7a1e6856a91041afa529a8be/2016/TUCTF_2016/Duck_Print_Web100/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `sql_injection`
**Platform:** 2016
**Difficulty:** 

## Description

We get simple web application, where we can register user and generate something called "Duck print" (hash calculated from couple of values). There's also validation of "Duck print", but only admin user is allowed. After registering a user, Duck print is generated with some additional factors (cookie in format {username:username,admin:0} and token): Also, in _generate.php_ source code there's a comment with SQL query, where we can find easy to exploit SQL Injection flaw ($username is used without any sanitization): Using one of the basics SQL Injection payloads as username in _register.php_, there's a long list of many interesting usernames used by other teams to solve this challenge: Result

## Concept

We get simple web application, where we can register user and generate something called "Duck print" (hash calculated from couple of values). There's also validation of "Duck print", but only admin user is allowed. After registering a user, Duck print is generated with some additional factors (cookie in format {username:username,admin:0} and token): Also, in _generate.php_ source code there's a comment with SQL query, where we can find easy to exploit SQL Injection flaw ($username is used without any sanitization): Using one of the basics SQL Injection payloads as username in _register.php_, there's a long list of many interesting usernames used by other teams to solve this challenge: Result

## Objective

Reproduce the documented solution for Duckprint (Web, 100pts) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution
- Solution (command 2)
- Solution (command 3)

## Tools

python

## Phases

### exploitation: Solution

We get simple web application, where we can register user and generate something called "Duck print" (hash calculated from couple of values). There's also validation of "Duck print", but only admin user is allowed. After registering a user, Duck print is generated with some additional factors (cookie in format {username:username,admin:0} and token): Also, in _generate.php_ source code there's a comment with SQL query, where we can find easy to exploit SQL Injection flaw ($username is used withou

Documented artifact:
Username:

**Expected:** DuckDuckGoose:1:d4rkw1ng

### exploitation: Solution (command 2)

We get simple web application, where we can register user and generate something called "Duck print" (hash calculated from couple of values). There's also validation of "Duck print", but only admin user is allowed. After registering a user, Duck print is generated with some additional factors (cookie in format {username:username,admin:0} and token): Also, in _generate.php_ source code there's a comment with SQL query, where we can find easy to exploit SQL Injection flaw ($username is used withou

Documented artifact:
admin' or 1=1--

**Expected:** DuckDuckGoose:1:d4rkw1ng

### exploitation: Solution (command 3)

We get simple web application, where we can register user and generate something called "Duck print" (hash calculated from couple of values). There's also validation of "Duck print", but only admin user is allowed. After registering a user, Duck print is generated with some additional factors (cookie in format {username:username,admin:0} and token): Also, in _generate.php_ source code there's a comment with SQL query, where we can find easy to exploit SQL Injection flaw ($username is used withou

```python
#!/usr/bin/python
import base64
import hashlib

# Generate SHA:
# sha256(b64(username) + "." + b64(cookie) + "." + b64(token))

username = "DuckDuckGoose"
token = <REDACTED_SECRET>"
cookie = '{"username":"DuckDuckGoose","admin":1}'

print hashlib.sha256(base64.b64encode(username) + "." + base64.b64encode(
    cookie) + "." + base64.b64encode(token)).hexdigest()

# Result: d626290acdc6a948a5f2b5c2850730f4e4b2bdbd36da01226a192985d20d787d
```

**Expected:** DuckDuckGoose:1:d4rkw1ng

## Source

- Repository: `bl4de/ctf`
- Path: `2016/TUCTF_2016/Duck_Print_Web100/README.md`
- Commit: `7e48b1a697a898ac7a1e6856a91041afa529a8be`
- URL: https://github.com/bl4de/ctf/blob/7e48b1a697a898ac7a1e6856a91041afa529a8be/2016/TUCTF_2016/Duck_Print_Web100/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
