# OUtbreak

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-5627A9D188ED50E1`
> Repository: Dvd848/CTFs
> Original path: 2025_AppSec-IL/OUtbreak.md
> Source: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2025_AppSec-IL/OUtbreak.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** 2025 AppSec IL
**Difficulty:** 

## Description

A legacy login system is still in use, but something about how it handles input seems strange. Can you can gain access without the creds? The application sources were attached. Click to view sources

## Concept

A legacy login system is still in use, but something about how it handles input seems strange. Can you can gain access without the creds? The application sources were attached. Click to view sources

## Objective

Reproduce the documented solution for OUtbreak and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution
- Solution (command 2)

## Tools

curl, python, file, docker

## Phases

### exploitation: Solution

We have a simple Flask application that connects to a backend LDAP server to query user authentication details. From the docker file, we know that the user name is "DaGoat" (the password in the docker is "secret" but it doesn't work). To login successfully, we need the search filter in authenticate_user to return some result: f"(&(cn={username})(userPassword={password}))" How do we do that without knowing the correct password? Luckily for us, the username and password that we provide get inserte

Documented artifact:
(&(cn=DaGoat)(userPassword=*)(objectClass=*))

### exploitation: Solution (command 2)

We have a simple Flask application that connects to a backend LDAP server to query user authentication details. From the docker file, we know that the user name is "DaGoat" (the password in the docker is "secret" but it doesn't work). To login successfully, we need the search filter in authenticate_user to return some result: f"(&(cn={username})(userPassword={password}))" How do we do that without knowing the correct password? Luckily for us, the username and password that we provide get inserte

```bash
┌──(user@kali3)-[/media/sf_CTFs/appsec/OUtbreak]
└─$ curl 'https://outbreak.appsecil.ctf.today/login' \
  -X POST \
  -H 'Content-Type: application/x-www-form-urlencoded' \
  --data-raw 'username=DaGoat&password=<REDACTED_SECRET>' -s | grep AppSec
        AppSec-<REDACTED_FLAG>
```

## Source

- Repository: `Dvd848/CTFs`
- Path: `2025_AppSec-IL/OUtbreak.md`
- Commit: `eaad41f2cb9679fd9be8ce6ab36018ec48008228`
- URL: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2025_AppSec-IL/OUtbreak.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
