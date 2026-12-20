# Secret Agent writeup

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-12FA53BBCACA6583`
> Repository: securinets-insat/Friendly-CTF-2024
> Original path: Web/SpecialAgent/solver/README.md
> Source: https://github.com/securinets-insat/Friendly-CTF-2024/blob/6535e0782a956af7a1f84f227d1c63189bc73a52/Web/SpecialAgent/solver/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** Friendly CTF 2024
**Difficulty:** 

## Description

Public friendly ctf 2024 write-up for Secret Agent writeup.

## Concept

Public friendly ctf 2024 write-up for Secret Agent writeup.

## Objective

Reproduce the documented solution for Secret Agent writeup and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Tools

burpsuite, curl

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

**Expected:** The User-Agent request header is a characteristic string that lets servers and network peers identify the application, operating system, vendor, and/or version of the requesting user agent.

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```bash
curl -X GET http://specialagent.web.securinets.tn/ -H "User-Agent: your_user_agent"
```

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

Documented artifact:

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

```bash
curl -X GET http://specialagent.web.securinets.tn/ -H "User-Agent: Agent_Z32"
```

## Source

- Repository: `securinets-insat/Friendly-CTF-2024`
- Path: `Web/SpecialAgent/solver/README.md`
- Commit: `6535e0782a956af7a1f84f227d1c63189bc73a52`
- URL: https://github.com/securinets-insat/Friendly-CTF-2024/blob/6535e0782a956af7a1f84f227d1c63189bc73a52/Web/SpecialAgent/solver/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
