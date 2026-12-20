# Admin's Secret

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-F0EC4127C1F55801`
> Repository: AnouarVision/ctf-writeups
> Original path: Olicyber/OIC/Web Security/23 - Admin'sSecret/writeup-en.md
> Source: https://github.com/AnouarVision/ctf-writeups/blob/dff6609cbff33e8f116a5157790641860c4357a0/Olicyber/OIC/Web%20Security/23%20-%20Admin'sSecret/writeup-en.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `sql_injection`
**Platform:** Unknown
**Difficulty:** 

## Description

I found this site where you can register, but only the administrator receives the most interesting information. Can you sneak in? A site with login and registration. The goal is to register as an administrator to obtain the flag.

## Concept

The original query: With the payload mypass123',true)# in the password field: The # comments out the rest of the query, so: A user is created with the chosen username The password is set to mypass123 admin is set to true The rest of the original query is ignored Important note: The injection must go in the password field, not the username field. We use # instead of -- because -- does not work correctly in MariaDB when followed by a comma.

## Objective

Reproduce the documented solution for Admin's Secret and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Step 1 — Code Analysis
- Step 1 — Code Analysis (command 2)
- Step 3 — Crafting the SQL Injection Payload
- Step 6 — Automated Exploit Script

## Tools

python

## Phases

### analysis: Step 1 — Code Analysis

The registration query is: Which translates to: Vulnerability: The $password variable is directly concatenated without sanitization — SQL Injection in the PASSWORD field!

```php
$sql = "INSERT INTO users(username,password,admin) VALUES ('" . $username . "','" . $password . "',false);";
```

### analysis: Step 1 — Code Analysis (command 2)

The registration query is: Which translates to: Vulnerability: The $password variable is directly concatenated without sanitization — SQL Injection in the PASSWORD field!

Documented artifact:
INSERT INTO users(username,password,admin) VALUES ('username', 'password', false);

### exploitation: Step 3 — Crafting the SQL Injection Payload

In the PASSWORD field (not the username!), enter: This transforms the query into: Explanation: mypass123',true) — closes the values list and sets admin = true — SQL comment (MySQL/MariaDB) that discards the rest of the original query Note: We use # instead of -- because in MariaDB, -- followed by a comma causes syntax errors.

Documented artifact:
INSERT INTO users(username,password,admin) VALUES ('username1230x','mypass123',true)#',false);

**Expected:** mypass123',true)#

### exploitation: Step 6 — Automated Exploit Script

See exploit.py for the full automated exploit.

```bash
python3 adminsecret.py
```

### analysis: Why It Works

The original query: With the payload mypass123',true)# in the password field: The # comments out the rest of the query, so: A user is created with the chosen username The password is set to mypass123 admin is set to true The rest of the original query is ignored Important note: The injection must go in the password field, not the username field. We use # instead of -- because -- does not work correctly in MariaDB when followed by a comma.

Documented artifact:
INSERT INTO users(username,password,admin) VALUES ('USERNAME','PASSWORD',false);

### analysis: Why It Works (command 2)

The original query: With the payload mypass123',true)# in the password field: The # comments out the rest of the query, so: A user is created with the chosen username The password is set to mypass123 admin is set to true The rest of the original query is ignored Important note: The injection must go in the password field, not the username field. We use # instead of -- because -- does not work correctly in MariaDB when followed by a comma.

Documented artifact:
INSERT INTO users(username,password,admin) VALUES ('username1230x','mypass123',true)#',false);

## Source

- Repository: `AnouarVision/ctf-writeups`
- Path: `Olicyber/OIC/Web Security/23 - Admin'sSecret/writeup-en.md`
- Commit: `dff6609cbff33e8f116a5157790641860c4357a0`
- URL: https://github.com/AnouarVision/ctf-writeups/blob/dff6609cbff33e8f116a5157790641860c4357a0/Olicyber/OIC/Web%20Security/23%20-%20Admin'sSecret/writeup-en.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
