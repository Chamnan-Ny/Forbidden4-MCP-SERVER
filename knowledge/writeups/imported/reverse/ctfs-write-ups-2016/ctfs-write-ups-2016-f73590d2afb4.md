# Cyber Security Challenge 2016: Mindblown

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-284B4230B90AB825`
> Repository: ctfs/write-ups-2016
> Original path: cyber-security-challenge-belgium-2016-qualifiers/Reverse Engineering/Mindblown/README.md
> Source: https://github.com/ctfs/write-ups-2016/blob/c7fa308d7bec1c276edaed93905e8605ed199aaf/cyber-security-challenge-belgium-2016-qualifiers/Reverse%20Engineering/Mindblown/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** Cyber Security Challenge Belgium 2016 Qualifiers
**Difficulty:** 

## Description

Category: Reverse Engineering Points: 50 Challenge designer: Mathy Vanhoef Description: This binary is running on the server at {target_ip}:1337. Try and get the flag!

## Concept

Category: Reverse Engineering Points: 50 Challenge designer: Mathy Vanhoef Description: This binary is running on the server at {target_ip}:1337. Try and get the flag!

## Objective

Reproduce the documented solution for Cyber Security Challenge 2016: Mindblown and recover the flag.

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

Let's run the program Lets create an empty file and give it to the program Enter 20 characters into the file and run the program once again. Investigating the binary in a debugger reveals that it's a "brainfuck" binary that expects "CSCBE16" as encoded input in order to retrieve the flag. The following python snippet generates this: Sending this input to the server IP address and port 1337 reveals the flag:

```bash
» ./mindblown64
Failed to open flag file (null): Bad address
```

**Expected:** reveals that it's a "brainfuck" binary that expects "CSCBE16" as encoded input in order to retrieve the flag.

### analysis: Write-up (command 2)

Let's run the program Lets create an empty file and give it to the program Enter 20 characters into the file and run the program once again. Investigating the binary in a debugger reveals that it's a "brainfuck" binary that expects "CSCBE16" as encoded input in order to retrieve the flag. The following python snippet generates this: Sending this input to the server IP address and port 1337 reveals the flag:

```bash
» touch flagfile
» ./mindblown64 flagfile
Failed to read 20-character flag from flagfile: Success
```

**Expected:** reveals that it's a "brainfuck" binary that expects "CSCBE16" as encoded input in order to retrieve the flag.

### analysis: Write-up (command 3)

Let's run the program Lets create an empty file and give it to the program Enter 20 characters into the file and run the program once again. Investigating the binary in a debugger reveals that it's a "brainfuck" binary that expects "CSCBE16" as encoded input in order to retrieve the flag. The following python snippet generates this: Sending this input to the server IP address and port 1337 reveals the flag:

```bash
» echo '01234567890123456789' > flagfile
» ./mindblown64 flagfile
Alarm clock
```

**Expected:** reveals that it's a "brainfuck" binary that expects "CSCBE16" as encoded input in order to retrieve the flag.

## Source

- Repository: `ctfs/write-ups-2016`
- Path: `cyber-security-challenge-belgium-2016-qualifiers/Reverse Engineering/Mindblown/README.md`
- Commit: `c7fa308d7bec1c276edaed93905e8605ed199aaf`
- URL: https://github.com/ctfs/write-ups-2016/blob/c7fa308d7bec1c276edaed93905e8605ed199aaf/cyber-security-challenge-belgium-2016-qualifiers/Reverse%20Engineering/Mindblown/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
