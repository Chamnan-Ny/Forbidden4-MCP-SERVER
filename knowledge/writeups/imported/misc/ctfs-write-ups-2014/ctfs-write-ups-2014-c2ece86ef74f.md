# tinyCTF 2014: Not exactly Alcatraz

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-B58622C0A2E67C89`
> Repository: ctfs/write-ups-2014
> Original path: tinyctf-2014/not-exactly-alcatraz/README.md
> Source: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/tinyctf-2014/not-exactly-alcatraz/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** Tinyctf 2014
**Difficulty:** 

## Description

Let’s unzip the provided pwn200.zip file: The extracted pwn200 file is a Python script. The script evaluates any Python code we enter, as long as it doesn’t contain the blacklisted words import, open, flag, eval, or exec. We need to find a way to break out of the sandbox and still read files. The simplest solution is to use file instead of open: Another possible solution that allows more generic code execution is the following: builtins.dict['ZXZhbA=='.decode('base64')] is equivalent to eval, and 'b3BlbignL2hvbWUvcHliYWJ5L2ZsYWcudHh0JykucmVhZCgp'.decode('base64') is open('/home/pybaby/flag.txt').read(). This prints the contents of the /home/pybaby/flag.txt file: The flag is <REDACTED_FLAG>

## Concept

Let’s unzip the provided pwn200.zip file: The extracted pwn200 file is a Python script. The script evaluates any Python code we enter, as long as it doesn’t contain the blacklisted words import, open, flag, eval, or exec. We need to find a way to break out of the sandbox and still read files. The simplest solution is to use file instead of open: Another possible solution that allows more generic code execution is the following: builtins.dict['ZXZhbA=='.decode('base64')] is equivalent to eval, and 'b3BlbignL2hvbWUvcHliYWJ5L2ZsYWcudHh0JykucmVhZCgp'.decode('base64') is open('/home/pybaby/flag.txt').read(). This prints the contents of the /home/pybaby/flag.txt file: The flag is <REDACTED_FLAG>

## Objective

Reproduce the documented solution for tinyCTF 2014: Not exactly Alcatraz and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up
- Write-up (command 2)
- Write-up (command 3)

## Tools

netcat, python, file

## Phases

### analysis: Write-up

Let’s unzip the provided pwn200.zip file: The extracted pwn200 file is a Python script. The script evaluates any Python code we enter, as long as it doesn’t contain the blacklisted words import, open, flag, eval, or exec. We need to find a way to break out of the sandbox and still read files. The simplest solution is to use file instead of open: Another possible solution that allows more generic code execution is the following: builtins.dict['ZXZhbA=='.decode('base64')] is equivalent to eval, an

```bash
unzip pwn200.zip
Archive:  pwn200.zip
  inflating: pwn200
```

### analysis: Write-up (command 2)

Let’s unzip the provided pwn200.zip file: The extracted pwn200 file is a Python script. The script evaluates any Python code we enter, as long as it doesn’t contain the blacklisted words import, open, flag, eval, or exec. We need to find a way to break out of the sandbox and still read files. The simplest solution is to use file instead of open: Another possible solution that allows more generic code execution is the following: builtins.dict['ZXZhbA=='.decode('base64')] is equivalent to eval, an

```bash
python pwn200

Welcome to Safe Interactive CPython Shell (SICS)
================================================

Rules:
    - Wash your dishes
    - Don't eat the yellow snow
    - Do not import anything
    - No peeking at files!

baby@sics:~$
1 + 1
2
```

### analysis: Write-up (command 3)

Let’s unzip the provided pwn200.zip file: The extracted pwn200 file is a Python script. The script evaluates any Python code we enter, as long as it doesn’t contain the blacklisted words import, open, flag, eval, or exec. We need to find a way to break out of the sandbox and still read files. The simplest solution is to use file instead of open: Another possible solution that allows more generic code execution is the following: builtins.dict['ZXZhbA=='.decode('base64')] is equivalent to eval, an

```python
file('/home/pybaby/fl\x61g.txt').read()
```

## Source

- Repository: `ctfs/write-ups-2014`
- Path: `tinyctf-2014/not-exactly-alcatraz/README.md`
- Commit: `b02bcbb2737907dd0aa39c5d4df1d1e270958f54`
- URL: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/tinyctf-2014/not-exactly-alcatraz/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
