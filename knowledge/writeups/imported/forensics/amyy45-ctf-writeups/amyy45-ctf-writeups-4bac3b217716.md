# Log-hunt

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-AACD91FCF09F2FAB`
> Repository: amyy45/CTF-Writeups
> Original path: CTFs/General/Log-hunt.md
> Source: https://github.com/amyy45/CTF-Writeups/blob/fe174afe45358ae08abcbf1cceae030f7d01734f/CTFs/General/Log-hunt.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** picoCTF
**Difficulty:** 

## Description

Challenge Name: Log Hunt Category: Forensics Difficulty: Easy Platform: picoCTF Author: Yahaya Meddy Date: *04-12-25*

## Concept

Find all flag fragments inside the logs and combine them in the correct order.

## Objective

Find all flag fragments inside the logs and combine them in the correct order.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 5/7 snippets parsed; none executed.

## Indicators

- 1. Download the logs
- 2. Search for picoCTF in the logs
- 2. Search for picoCTF in the logs (command 2)
- 3. Search for all flagged parts

## Tools

wget, python

## Phases

### analysis: 1. Download the logs

Perform the documented 1. Download the logs step.

```bash
wget https://challenge-files.picoctf.net/c_amiable_citadel/49cec6157142f24a599f4164d5b63322c2494f801390d6f22eb91b3aa592bc66/server.log
```

### analysis: 2. Search for picoCTF in the logs

Perform the documented 2. Search for picoCTF in the logs step.

```bash
grep -i "picoCTF" server.log
```

### analysis: 2. Search for picoCTF in the logs (command 2)

Perform the documented 2. Search for picoCTF in the logs step.

```bash
<REDACTED_FLAG>
<REDACTED_FLAG>
sk1lls_
```

### flag_recovery: 3. Search for all flagged parts

Perform the documented 3. Search for all flagged parts step.

```bash
grep -i "FLAGPART" server.log
```

### flag_recovery: 3. Search for all flagged parts (command 2)

Perform the documented 3. Search for all flagged parts step.

```bash
<REDACTED_FLAG>
```

### analysis: 4. Combine fragments in logical order

Flag parts clearly form a readable phrase: <REDACTED_FLAG> Putting them together:

```bash
<REDACTED_FLAG>
```

### flag_recovery: 🧩  4. Final Flag

Perform the documented 🧩  4. Final Flag step.

```bash
<REDACTED_FLAG>
```

## Source

- Repository: `amyy45/CTF-Writeups`
- Path: `CTFs/General/Log-hunt.md`
- Commit: `fe174afe45358ae08abcbf1cceae030f7d01734f`
- URL: https://github.com/amyy45/CTF-Writeups/blob/fe174afe45358ae08abcbf1cceae030f7d01734f/CTFs/General/Log-hunt.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
