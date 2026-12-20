# Web and DNS OSINT - DS Store Directory Enumeration with Python-dsstore (35C3 2018)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-114BA3E189A56534`
> Repository: ljagiello/ctf-skills
> Original path: ctf-osint/web-and-dns.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-osint/web-and-dns.md#ds-store-directory-enumeration-with-python-dsstore-35c3-2018
> License: MIT
> Validation: unverified
> Verification: imported
> Category: osint

**Category:** `osint`
**Subcategory:** `general`
**Platform:** CTF Skills
**Difficulty:** 

## Description

macOS .DS_Store files leak directory listings even when the web server hides them behind robots.txt or obscured paths. Download .DS_Store wherever possible (root, /uploads/, /static/) and parse it to enumerate filenames that are otherwise un-guessable.

## Concept

Apply the documented DS Store Directory Enumeration with Python-dsstore (35C3 2018) technique when a challenge shows the same pattern.

## Objective

Apply the documented DS Store Directory Enumeration with Python-dsstore (35C3 2018) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- macOS .DS_Store files leak directory listings even when the web server hides them behind robots.txt or obscured paths. Download .DS_Store wherever possible (root, /uploads/, /stati
- DS Store Directory Enumeration with Python-dsstore (35C3 2018)

## Tools

curl, python, file

## Phases

### analysis: Recognize DS Store Directory Enumeration with Python-dsstore (35C3 2018)

macOS .DS_Store files leak directory listings even when the web server hides them behind robots.txt or obscured paths. Download .DS_Store wherever possible (root, /uploads/, /static/) and parse it to enumerate filenames that are otherwise un-guessable.

### exploitation: DS Store Directory Enumeration with Python-dsstore (35C3 2018)

Apply the documented ds store directory enumeration with python-dsstore (35c3 2018) technique with challenge-specific parameters and inspect the result.

```bash
curl -sO https://target/.DS_Store
python3 -m dsstore .DS_Store
# prints every file the Finder ever saw in that directory
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-osint/web-and-dns.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-osint/web-and-dns.md#ds-store-directory-enumeration-with-python-dsstore-35c3-2018

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
