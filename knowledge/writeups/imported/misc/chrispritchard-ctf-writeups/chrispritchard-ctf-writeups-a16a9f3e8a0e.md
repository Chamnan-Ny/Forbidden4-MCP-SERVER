# Library

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-96722E313C4BE381`
> Repository: ChrisPritchard/ctf-writeups
> Original path: tryhackme-rooms/bsidesgtlibrary.md
> Source: https://github.com/ChrisPritchard/ctf-writeups/blob/44f7d6b618d32e84c253de469c92d5eaefad8602/tryhackme-rooms/bsidesgtlibrary.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** TryHackMe
**Difficulty:** 

## Description

Public tryhackme write-up for Library.

## Concept

Reproduce the documented solution for Library and recover the flag.

## Objective

Reproduce the documented solution for Library and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3

## Tools

gobuster, dirb, nikto, python, file, hydra

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

**Expected:** User-agent: rockyou 
Disallow: /

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```python
!/usr/bin/env python
import os
import zipfile

def zipdir(path, ziph):
    for root, dirs, files in os.walk(path):
        for file in files:
            ziph.write(os.path.join(root, file))

if __name__ == '__main__':
    zipf = zipfile.ZipFile('/var/backups/website.zip', 'w', zipfile.ZIP_DEFLATED)
    zipdir('/var/www/html', zipf)
    zipf.close()
```

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

Documented artifact:
Matching Defaults entries for meliodas on ubuntu:
    env_reset, mail_badpass, secure_path=/usr/local/sbin\:/usr/local/bin\:/usr/sbin\:/usr/bin\:/sbin\:/bin\:/snap/bin

User meliodas may run the following commands on ubuntu:
    (ALL) NOPASSWD: /usr/bin/python* /home/meliodas/bak.py

## Source

- Repository: `ChrisPritchard/ctf-writeups`
- Path: `tryhackme-rooms/bsidesgtlibrary.md`
- Commit: `44f7d6b618d32e84c253de469c92d5eaefad8602`
- URL: https://github.com/ChrisPritchard/ctf-writeups/blob/44f7d6b618d32e84c253de469c92d5eaefad8602/tryhackme-rooms/bsidesgtlibrary.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
