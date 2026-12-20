# Python Wrangling

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-F667486623E876C9`
> Repository: vivian-dai/PicoCTF2021-Writeup
> Original path: General Skills/Python Wrangling/README.md
> Source: https://github.com/vivian-dai/PicoCTF2021-Writeup/blob/628e5eb69d504234fcb1581cb4c7d3d8c09b4fb8/General%20Skills/Python%20Wrangling/README.md
> License: GPL
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

Python scripts are invoked kind of like programs in the Terminal... Can you run this Python script using this password to get the flag?

## Concept

Python scripts are invoked kind of like programs in the Terminal... Can you run this Python script using this password to get the flag?

## Objective

Reproduce the documented solution for Python Wrangling and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Approach
- Approach (command 2)

## Tools

wget, python, file

## Phases

### analysis: Approach

I tried running the code in the IDE but that didn't work. I navigated to the directory where the Python file was (make sure the flag file is in the same directory) and used python -d flag.txt.en (-d for decode I'm guessing, -e is probably encode). This asked for the password which I pasted from pw.txt and then it outputted the flag. Note (issue here): if you are running this on Python 2, buffer doesn't work the same way as it does in Python 3. Line 49 of the Python script: needs to be replaced w

```python
sys.stdout.buffer.write(data_c)
```

**Expected:** outputted the flag.

**Fallback:** if you are running this on Python 2, buffer doesn't work the same way as it does in Python 3.

### analysis: Approach (command 2)

I tried running the code in the IDE but that didn't work. I navigated to the directory where the Python file was (make sure the flag file is in the same directory) and used python -d flag.txt.en (-d for decode I'm guessing, -e is probably encode). This asked for the password which I pasted from pw.txt and then it outputted the flag. Note (issue here): if you are running this on Python 2, buffer doesn't work the same way as it does in Python 3. Line 49 of the Python script: needs to be replaced w

```python
sys.stdout.write(data_c)
```

**Expected:** outputted the flag.

**Fallback:** if you are running this on Python 2, buffer doesn't work the same way as it does in Python 3.

## Source

- Repository: `vivian-dai/PicoCTF2021-Writeup`
- Path: `General Skills/Python Wrangling/README.md`
- Commit: `628e5eb69d504234fcb1581cb4c7d3d8c09b4fb8`
- URL: https://github.com/vivian-dai/PicoCTF2021-Writeup/blob/628e5eb69d504234fcb1581cb4c7d3d8c09b4fb8/General%20Skills/Python%20Wrangling/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
