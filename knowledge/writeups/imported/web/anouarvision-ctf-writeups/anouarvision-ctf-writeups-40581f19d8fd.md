# Basic SQLi

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-8F819383693122BD`
> Repository: AnouarVision/ctf-writeups
> Original path: Olicyber/OIC/Web Security/12 - BasicSQLi/writeup-en.md
> Source: https://github.com/AnouarVision/ctf-writeups/blob/dff6609cbff33e8f116a5157790641860c4357a0/Olicyber/OIC/Web%20Security/12%20-%20BasicSQLi/writeup-en.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `sql_injection`
**Platform:** Unknown
**Difficulty:** 

## Description

I built my first PHP website and stored a flag in my "admin" account — can you steal it? A login page vulnerable to SQL injection. The goal is to bypass authentication and gain access to the admin account.

## Concept

The site presents a simple login form with two fields: Username Password The page hints that the flag is stored in the admin account.

## Objective

Reproduce the documented solution for Basic SQLi and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Step 2 — Identifying the Vulnerability
- Step 3 — Crafting the SQL Injection Payload
- Step 3 — Crafting the SQL Injection Payload (command 2)
- Step 3 — Crafting the SQL Injection Payload (command 3)

## Phases

### analysis: Step 2 — Identifying the Vulnerability

The site is vulnerable to SQL Injection. The PHP query behind the login form is likely something like: If this query is executed without input sanitization, we can manipulate it by injecting special SQL characters.

```php
$query = "SELECT * FROM users WHERE username = '" . $_POST['username'] . "' AND password = '" . $_POST['password'] . "'";
```

### exploitation: Step 3 — Crafting the SQL Injection Payload

To bypass authentication and access the admin account, we use the following payload in the username field: Payload breakdown: The query becomes: Which is equivalent to: This query always returns the admin account, bypassing the password check entirely.

Documented artifact:
admin' OR 1=1 -- -

**Expected:** returns the admin account, bypassing the password check entirely.

### exploitation: Step 3 — Crafting the SQL Injection Payload (command 2)

To bypass authentication and access the admin account, we use the following payload in the username field: Payload breakdown: The query becomes: Which is equivalent to: This query always returns the admin account, bypassing the password check entirely.

Documented artifact:
SELECT * FROM users WHERE username = 'admin' OR 1=1 -- -' AND password = <REDACTED_SECRET>'

**Expected:** returns the admin account, bypassing the password check entirely.

### exploitation: Step 3 — Crafting the SQL Injection Payload (command 3)

To bypass authentication and access the admin account, we use the following payload in the username field: Payload breakdown: The query becomes: Which is equivalent to: This query always returns the admin account, bypassing the password check entirely.

Documented artifact:
SELECT * FROM users WHERE username = 'admin' OR 1=1

**Expected:** returns the admin account, bypassing the password check entirely.

### analysis: Step 5 — Result

After submitting the form with the SQL injection payload, the page shows:

Documented artifact:
Hello Admin!
The flag is flag{...}

## Source

- Repository: `AnouarVision/ctf-writeups`
- Path: `Olicyber/OIC/Web Security/12 - BasicSQLi/writeup-en.md`
- Commit: `dff6609cbff33e8f116a5157790641860c4357a0`
- URL: https://github.com/AnouarVision/ctf-writeups/blob/dff6609cbff33e8f116a5157790641860c4357a0/Olicyber/OIC/Web%20Security/12%20-%20BasicSQLi/writeup-en.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
