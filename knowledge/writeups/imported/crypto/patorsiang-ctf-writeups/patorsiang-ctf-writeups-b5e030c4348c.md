# Keygenme Py

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-40E232C84BCF3DDC`
> Repository: patorsiang/ctf-writeups
> Original path: practice/cylabacademy/challenges/beginners-guide-to-the-challenge-library/keygenme-py/README.md
> Source: https://github.com/patorsiang/ctf-writeups/blob/035b7b41773f74bca12eb1cda7b3facfa567966b/practice/cylabacademy/challenges/beginners-guide-to-the-challenge-library/keygenme-py/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** CyLab Academy / picoCTF
**Difficulty:** 

## Description

The challenge gives a trial Python program for an "Arcane Calculator." The goal is to generate a valid license key that unlocks the full version. This is reverse engineering from source code. The important part is not the calculator menu. The important part is the license validation function.

## Concept

The challenge gives a trial Python program for an "Arcane Calculator." The goal is to generate a valid license key that unlocks the full version. This is reverse engineering from source code. The important part is not the calculator menu. The important part is the license validation function.

## Objective

Reproduce the documented solution for Keygenme Py and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- First Observations
- Key Idea
- Key Idea (command 2)
- Solution Walkthrough

## Tools

python, strings

## Phases

### analysis: First Observations

Running the trial with the system python failed because the global interpreter did not have cryptography installed: The repo virtualenv already had the dependency, so the working command was: When running an interactive program, stdin must stay open. A non-interactive run can fail at input() with:

```bash
.venv/bin/python practice/cylabacademy/challenges/beginners-guide-to-the-challenge-library/keygenme-py/keygenme-trial.py
```

**Expected:** ModuleNotFoundError: No module named 'cryptography'
...
EOFError: EOF when reading a line

### analysis: Key Idea

Read the key checker instead of guessing license keys. The program defines the fixed parts of the key near the top: That means the license key must have this shape: The dynamic 8-character part comes from selected characters in:

```python
key_part_static1_trial = "<REDACTED_FLAG>"
```

**Expected:** <REDACTED_FLAG>

### analysis: Key Idea (command 2)

Read the key checker instead of guessing license keys. The program defines the fixed parts of the key near the top: That means the license key must have this shape: The dynamic 8-character part comes from selected characters in:

```python
hashlib.sha256(b"BENNETT").hexdigest()
```

**Expected:** <REDACTED_FLAG>

### exploitation: Solution Walkthrough

The trial username appears in two forms: When the user enters a license key, the program passes the byte-string username into check_key(): Inside check_key(), the static prefix is checked first. Then the program compares each dynamic character against selected positions from the SHA-256 hex digest: So the dynamic characters use these hash indexes: Compute the hash and select those positions: Output: Build the full license key: After entering that key, the trial decrypts the full version:

```python
username_trial = "BENNETT"
bUsername_trial = b"BENNETT"
```

**Expected:** 4, 5, 3, 6, 2, 7, 1, 8
...
ba6c084a4d888e1f7c3b0fc71d61c4625708bd915b5e0e60eb73e1667251b567
08c46aa4
...
<REDACTED_FLAG>
...
Full version written to 'keygenme.py'.

### exploitation: Solution Walkthrough (command 2)

The trial username appears in two forms: When the user enters a license key, the program passes the byte-string username into check_key(): Inside check_key(), the static prefix is checked first. Then the program compares each dynamic character against selected positions from the SHA-256 hex digest: So the dynamic characters use these hash indexes: Compute the hash and select those positions: Output: Build the full license key: After entering that key, the trial decrypts the full version:

```python
if check_key(user_key, bUsername_trial):
```

**Expected:** 4, 5, 3, 6, 2, 7, 1, 8
...
ba6c084a4d888e1f7c3b0fc71d61c4625708bd915b5e0e60eb73e1667251b567
08c46aa4
...
<REDACTED_FLAG>
...
Full version written to 'keygenme.py'.

### exploitation: Solution Walkthrough (command 3)

The trial username appears in two forms: When the user enters a license key, the program passes the byte-string username into check_key(): Inside check_key(), the static prefix is checked first. Then the program compares each dynamic character against selected positions from the SHA-256 hex digest: So the dynamic characters use these hash indexes: Compute the hash and select those positions: Output: Build the full license key: After entering that key, the trial decrypts the full version:

```python
if key[i] != hashlib.sha256(username_trial).hexdigest()[4]:
if key[i] != hashlib.sha256(username_trial).hexdigest()[5]:
if key[i] != hashlib.sha256(username_trial).hexdigest()[3]:
if key[i] != hashlib.sha256(username_trial).hexdigest()[6]:
if key[i] != hashlib.sha256(username_trial).hexdigest()[2]:
if key[i] != hashlib.sha256(username_trial).hexdigest()[7]:
if key[i] != hashlib.sha256(username_trial).hexdigest()[1]:
if key[i] != hashlib.sha256(username_trial).hexdigest()[8]:
```

**Expected:** 4, 5, 3, 6, 2, 7, 1, 8
...
ba6c084a4d888e1f7c3b0fc71d61c4625708bd915b5e0e60eb73e1667251b567
08c46aa4
...
<REDACTED_FLAG>
...
Full version written to 'keygenme.py'.

### analysis: Commands Or Script

Run from the repo root to derive the dynamic part: Run the challenge from its directory so the generated full version stays with the challenge files: Then choose c and enter:

```bash
.venv/bin/python -c "import hashlib; h=hashlib.sha256(b'BENNETT').hexdigest(); print(''.join(h[i] for i in [4,5,3,6,2,7,1,8]))"
```

**Expected:** <REDACTED_FLAG>

### analysis: Commands Or Script (command 2)

Run from the repo root to derive the dynamic part: Run the challenge from its directory so the generated full version stays with the challenge files: Then choose c and enter:

```bash
cd practice/cylabacademy/challenges/beginners-guide-to-the-challenge-library/keygenme-py
../../../../../.venv/bin/python keygenme-trial.py
```

**Expected:** <REDACTED_FLAG>

### flag_recovery: Flag

Perform the documented Flag step.

**Expected:** <REDACTED_FLAG>

## Lessons Learned

- In source-based reverse engineering, start from the validation function.
- A hash does not need to be reversed if the program tells you exactly which
- Python byte strings like b"BENNETT" matter because hashes operate on bytes.
- Run interactive programs in a terminal session, or pipe input deliberately.

## Source

- Repository: `patorsiang/ctf-writeups`
- Path: `practice/cylabacademy/challenges/beginners-guide-to-the-challenge-library/keygenme-py/README.md`
- Commit: `035b7b41773f74bca12eb1cda7b3facfa567966b`
- URL: https://github.com/patorsiang/ctf-writeups/blob/035b7b41773f74bca12eb1cda7b3facfa567966b/practice/cylabacademy/challenges/beginners-guide-to-the-challenge-library/keygenme-py/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
