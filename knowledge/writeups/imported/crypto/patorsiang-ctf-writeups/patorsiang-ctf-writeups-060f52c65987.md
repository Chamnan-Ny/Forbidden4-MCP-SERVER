# Python Wrangling

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-6E0021ED111BE21A`
> Repository: patorsiang/ctf-writeups
> Original path: practice/cylabacademy/challenges/beginners-guide-to-the-challenge-library/python-wrangling/README.md
> Source: https://github.com/patorsiang/ctf-writeups/blob/035b7b41773f74bca12eb1cda7b3facfa567966b/practice/cylabacademy/challenges/beginners-guide-to-the-challenge-library/python-wrangling/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** CyLab Academy / picoCTF
**Difficulty:** 

## Description

The challenge provides a Python helper script, an encrypted flag file, and a password file. Use the script to decrypt flag.txt.en and recover the picoCTF flag.

## Concept

The challenge provides a Python helper script, an encrypted flag file, and a password file. Use the script to decrypt flag.txt.en and recover the picoCTF flag.

## Objective

Reproduce the documented solution for Python Wrangling and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- First Observations
- What I Tried
- What I Tried (command 2)
- Key Idea

## Tools

python, file

## Phases

### analysis: First Observations

The script imports cryptography.fernet.Fernet, so it needs the cryptography Python package before it can run.

```bash
file ende.py flag.txt.en password.txt
```

**Expected:** ende.py:      Python script text executable, ASCII text
flag.txt.en:  ASCII text, with no line terminators
password.txt: ASCII text

### analysis: What I Tried

Trying to run the script name directly did not work: That happens because the current directory is not searched as a command path by default. Running it through Python is the right habit: At first, that failed because cryptography was missing. Since the system Python environment is externally managed, I created a local virtual environment for this challenge.

```bash
ende.py -h
```

**Expected:** zsh: command not found: ende.py

### analysis: What I Tried (command 2)

Trying to run the script name directly did not work: That happens because the current directory is not searched as a command path by default. Running it through Python is the right habit: At first, that failed because cryptography was missing. Since the system Python environment is externally managed, I created a local virtual environment for this challenge.

```bash
python ende.py -h
```

**Expected:** zsh: command not found: ende.py

### analysis: Key Idea

Read the script's interface instead of guessing. The help text shows that decryption uses: The password is provided separately in password.txt. The script can prompt for it interactively, or it can receive the password as a third command-line argument.

```bash
python ende.py -d
```

**Expected:** shows that decryption uses: The password is provided separately in password.

### exploitation: Solution Walkthrough

From the challenge folder, create a local environment and install the required dependency: Check the script help: Decrypt the encrypted flag file: Output:

```bash
python3 -m venv .venv
.venv/bin/python -m pip install --no-cache-dir cryptography
```

**Expected:** Usage: ende.py (-e/-d) [file]
Examples:
  To decrypt a file named 'pole.txt', do: '$ python ende.py -d pole.txt'
...
<REDACTED_FLAG>

### exploitation: Solution Walkthrough (command 2)

From the challenge folder, create a local environment and install the required dependency: Check the script help: Decrypt the encrypted flag file: Output:

```bash
.venv/bin/python ende.py -h
```

**Expected:** Usage: ende.py (-e/-d) [file]
Examples:
  To decrypt a file named 'pole.txt', do: '$ python ende.py -d pole.txt'
...
<REDACTED_FLAG>

### exploitation: Solution Walkthrough (command 3)

From the challenge folder, create a local environment and install the required dependency: Check the script help: Decrypt the encrypted flag file: Output:

```bash
.venv/bin/python ende.py -d flag.txt.en "$(cat password.txt)"
```

**Expected:** Usage: ende.py (-e/-d) [file]
Examples:
  To decrypt a file named 'pole.txt', do: '$ python ende.py -d pole.txt'
...
<REDACTED_FLAG>

### analysis: Commands Or Script

Perform the documented Commands Or Script step.

```bash
cd practice/cylabacademy/challenges/beginners-guide-to-the-challenge-library/python-wrangling
python3 -m venv .venv
.venv/bin/python -m pip install --no-cache-dir cryptography
.venv/bin/python ende.py -d flag.txt.en "$(cat password.txt)"
```

### flag_recovery: Flag

Perform the documented Flag step.

**Expected:** <REDACTED_FLAG>

## Lessons Learned

- Use python script.py ... when a Python file is not installed as a shell
- cd only affects the current shell session; commands run from another working
- Use a virtual environment when a Python package is needed for one challenge.
- Read helper-script usage before solving; the intended decrypt mode was already

## Source

- Repository: `patorsiang/ctf-writeups`
- Path: `practice/cylabacademy/challenges/beginners-guide-to-the-challenge-library/python-wrangling/README.md`
- Commit: `035b7b41773f74bca12eb1cda7b3facfa567966b`
- URL: https://github.com/patorsiang/ctf-writeups/blob/035b7b41773f74bca12eb1cda7b3facfa567966b/practice/cylabacademy/challenges/beginners-guide-to-the-challenge-library/python-wrangling/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
