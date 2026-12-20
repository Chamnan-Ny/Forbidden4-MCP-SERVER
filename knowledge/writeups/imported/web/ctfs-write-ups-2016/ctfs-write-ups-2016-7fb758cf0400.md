# IceCTF-2016 : flag-storage-50

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-89EC24B8CB0BD5A2`
> Repository: ctfs/write-ups-2016
> Original path: icectf-2016/web/flag-storage-50/readme.md
> Source: https://github.com/ctfs/write-ups-2016/blob/c7fa308d7bec1c276edaed93905e8605ed199aaf/icectf-2016/web/flag-storage-50/readme.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** IceCTF 2016
**Difficulty:** 

## Description

Normally, passwords are sent to the server encrypted only through SSL/TLS to ther server, where they are sanitized, hashed, and compared. However, looking through the source code, it is apparent that a JavaScript function exists to SHA-256 hash the password before it is sent to the server (we can assume they don't hash again on server). Logging in with any creds, and analyzing the POST request reveals the hash e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855, which from reasearch, is the hash of a null string. We need to keep the same hash, but with a different, malicious password. Either by editing the POST request as it's sent, or with curl filtered by grep: will filter out

## Concept

Normally, passwords are sent to the server encrypted only through SSL/TLS to ther server, where they are sanitized, hashed, and compared. However, looking through the source code, it is apparent that a JavaScript function exists to SHA-256 hash the password before it is sent to the server (we can assume they don't hash again on server). Logging in with any creds, and analyzing the POST request reveals the hash e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855, which from reasearch, is the hash of a null string. We need to keep the same hash, but with a different, malicious password. Either by editing the POST request as it's sent, or with curl filtered by grep: will filter out

## Objective

Reproduce the documented solution for IceCTF-2016 : flag-storage-50 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Writeup

## Tools

curl

## Phases

### analysis: Writeup

Normally, passwords are sent to the server encrypted only through SSL/TLS to ther server, where they are sanitized, hashed, and compared. However, looking through the source code, it is apparent that a JavaScript function exists to SHA-256 hash the password before it is sent to the server (we can assume they don't hash again on server). Logging in with any creds, and analyzing the POST request reveals the hash e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855, which from reasearch

```bash
curl -s -iL flagstorage.vuln.icec.tf/login.php -d "username=admin&password=1'+OR+'1'='1&password_plain=e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855"|grep IceCTF
```

**Expected:** reveals the hash e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855, which from reasearch, is the hash of a null string.

## Source

- Repository: `ctfs/write-ups-2016`
- Path: `icectf-2016/web/flag-storage-50/readme.md`
- Commit: `c7fa308d7bec1c276edaed93905e8605ed199aaf`
- URL: https://github.com/ctfs/write-ups-2016/blob/c7fa308d7bec1c276edaed93905e8605ed199aaf/icectf-2016/web/flag-storage-50/readme.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
