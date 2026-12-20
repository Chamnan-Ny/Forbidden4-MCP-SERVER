# Vecnet

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-27715023EF8E269B`
> Repository: kristoferUA/sunshine-CTF-2026-writeups
> Original path: Vecnet-writeup/README.md
> Source: https://github.com/kristoferUA/sunshine-CTF-2026-writeups/blob/2e12fc9ed79dfea1ebff0d55f06614e1522bba8f/Vecnet-writeup/README.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

The website exposed /.git/logs/HEAD. Its history showed that an internal configuration file containing credentials had been added and then removed. Fetching the earlier Git object recovered the MailHog login and the ChromaDB API key. The current Git tree also revealed that fetch.php only accepts one hard-coded localhost URL, which can be supplied to download the encrypted specs.7z archive.

## Concept

The website exposed /.git/logs/HEAD. Its history showed that an internal configuration file containing credentials had been added and then removed. Fetching the earlier Git object recovered the MailHog login and the ChromaDB API key. The current Git tree also revealed that fetch.php only accepts one hard-coded localhost URL, which can be supplied to download the encrypted specs.7z archive.

## Objective

Reproduce the documented solution for Vecnet and recover the flag.

## Prerequisites

- Install: python -m pip install -r requirements.txt

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Reproducing the result
- Result

## Tools

python, file, git

## Phases

### analysis: Reproducing the result

Python 3.10 or newer is recommended. The first run downloads the Vec2Text checkpoints. The solver connects to the live challenge, reads the exposed Git objects and internal services, downloads the archive, and prints the recovered flag.

```bash
python -m venv .venv
source .venv/bin/activate                 # Windows: .venv\Scripts\activate
python -m pip install -r requirements.txt
python solve.py
```

### analysis: Result

The recovered flag is:

**Expected:** <REDACTED_FLAG>

## Source

- Repository: `kristoferUA/sunshine-CTF-2026-writeups`
- Path: `Vecnet-writeup/README.md`
- Commit: `2e12fc9ed79dfea1ebff0d55f06614e1522bba8f`
- URL: https://github.com/kristoferUA/sunshine-CTF-2026-writeups/blob/2e12fc9ed79dfea1ebff0d55f06614e1522bba8f/Vecnet-writeup/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
