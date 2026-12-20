# Password Profiler

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-4A89539649E87829`
> Repository: La-Salle-Cyber-Security/PicoCTF-Writeups-2026-LSCSC
> Original path: General Skills/password_profiler.md
> Source: https://github.com/La-Salle-Cyber-Security/PicoCTF-Writeups-2026-LSCSC/blob/d7983165cb1784b022a2faaf485b62fcc30280e2/General%20Skills/password_profiler.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `hash_cracking`
**Platform:** Unknown
**Difficulty:** 

## Description

We intercepted a suspicious file from a system, but instead of the password itself, it only contains its SHA-1 hash. Using OSINT techniques and personal information about the target, generate a password list and recover the password that matches the hash. Provided files: userinfo.txt hash.txt check_password.py

## Concept

The userinfo.txt file contains personal information about the target: The file hash.txt contains the SHA-1 hash: The script check_password.py checks a wordlist against the hash. Important section of the script: This confirms the password is hashed using SHA-1.

## Objective

Reproduce the documented solution for Password Profiler and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Initial Analysis
- Generate Wordlist
- Generate Wordlist (command 2)
- Crack the Password

## Tools

python, file

## Phases

### analysis: Initial Analysis

The userinfo.txt file contains personal information about the target: The file hash.txt contains the SHA-1 hash: The script check_password.py checks a wordlist against the hash. Important section of the script: This confirms the password is hashed using SHA-1.

Documented artifact:
First Name: Alice
Surname: Johnson
Nickname: AJ
Birthdate: 15-07-1990
Partner's Name: Bob
Child's Name: Charlie

**Expected:** 968c2349040273dd57dc4be7e238c5ac200ceac5
...
hashlib.sha1(password.encode()).hexdigest()

### analysis: Generate Wordlist

Run CUPP: Enter the known information when prompted: CUPP generates a password list such as: Rename or use it as the required wordlist:

Documented artifact:
First Name: Alice
Surname: Johnson
Nickname: AJ
Birthdate: 15071990
Partner: Bob
Child: Charlie

**Expected:** cupp -i
...
alice.txt

### analysis: Generate Wordlist (command 2)

Run CUPP: Enter the known information when prompted: CUPP generates a password list such as: Rename or use it as the required wordlist:

```bash
mv alice.txt passwords.txt
```

**Expected:** cupp -i
...
alice.txt

### analysis: Crack the Password

Run the provided script: The script iterates through the generated password list and compares SHA-1 hashes until it finds a match.

```bash
python3 check_password.py
```

### analysis: Result

The script prints:

Documented artifact:
Password found: picoCTF{...}

## Lessons Learned

- Many users create passwords based on personal information
- OSINT data can dramatically reduce password search space
- Tools like CUPP automate targeted wordlist generation
- Hash cracking often relies on smart wordlists, not brute force

## Source

- Repository: `La-Salle-Cyber-Security/PicoCTF-Writeups-2026-LSCSC`
- Path: `General Skills/password_profiler.md`
- Commit: `d7983165cb1784b022a2faaf485b62fcc30280e2`
- URL: https://github.com/La-Salle-Cyber-Security/PicoCTF-Writeups-2026-LSCSC/blob/d7983165cb1784b022a2faaf485b62fcc30280e2/General%20Skills/password_profiler.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
