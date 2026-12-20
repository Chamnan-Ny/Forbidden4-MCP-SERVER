# blame game

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-0ACE13B70E19657D`
> Repository: amyy45/CTF-Writeups
> Original path: CTFs/General/blame_game.md
> Source: https://github.com/amyy45/CTF-Writeups/blob/fe174afe45358ae08abcbf1cceae030f7d01734f/CTFs/General/blame_game.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** picoCTF 2024
**Difficulty:** 

## Description

Challenge Name: Blame Game Category: General Skills Difficulty: Easy Platform: picoCTF 2024 Author: JEFFERY JOHN Date: *06-03-26*

## Concept

Reproduce the documented solution for blame game and recover the flag.

## Objective

Reproduce the documented solution for blame game and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 3/3 snippets parsed; none executed.

## Indicators

- 3.1 Download and Extract
- 3.2 Check Commit History
- 3.3 Run git blame
- 3.3 Run git blame (command 2)

## Tools

wget, python, file, john, git

## Phases

### exfiltration: 3.1 Download and Extract

Perform the documented 3.1 Download and Extract step.

```bash
wget https://artifacts.picoctf.net/c_titan/159/challenge.zip
unzip challenge.zip  # type A if prompted
cd drop-in
```

### analysis: 3.2 Check Commit History

Output shows 50+ commits all named "important business work" — no flag in messages.

```bash
git log --oneline
```

**Expected:** Output shows 50+ commits all named "important business work" — no flag in messages.

### analysis: 3.3 Run git blame

Output: The author name field in git blame contains the flag!

```bash
git blame message.py
```

### analysis: 3.3 Run git blame (command 2)

Output: The author name field in git blame contains the flag!

Documented artifact:
23e9d4ce (<REDACTED_FLAG> 2024-03-12 00:07:15 +0000 1) print("Hello, World!"

### flag_recovery: 🧩 4. Final Flag

Perform the documented 🧩 4. Final Flag step.

Documented artifact:
<REDACTED_FLAG>

## Source

- Repository: `amyy45/CTF-Writeups`
- Path: `CTFs/General/blame_game.md`
- Commit: `fe174afe45358ae08abcbf1cceae030f7d01734f`
- URL: https://github.com/amyy45/CTF-Writeups/blob/fe174afe45358ae08abcbf1cceae030f7d01734f/CTFs/General/blame_game.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
