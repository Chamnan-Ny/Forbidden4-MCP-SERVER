# Boston Key Party CTF 2015: Wellington

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-84839DFB94A08356`
> Repository: ctfs/write-ups-2015
> Original path: boston-key-party-2015/reversing/wellington/README.md
> Source: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/boston-key-party-2015/reversing/wellington/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** Boston Key Party 2015
**Difficulty:** 

## Description

by polym This writeup is similar and somewhat based on this remote writeup. After finding out that we are given an ELF file, We first use strings and grep to find suspicious strings: We see that there are Prolog files, probably from a Gnu Prolog variant implementation. This is also consistent with the hint that the flag ends with a dot ., since prolog statements end with a dot. So we run the program: We have to insert a password. After some testing, we see that some input (e.g. X.), does result in a WiN text and others do result in LOSE. However, if you type in a multiline input, the program breaks and you are greeted with a prolog interpreter message: Pressing Tab twice, we see several proc

## Concept

by polym This writeup is similar and somewhat based on this remote writeup. After finding out that we are given an ELF file, We first use strings and grep to find suspicious strings: We see that there are Prolog files, probably from a Gnu Prolog variant implementation. This is also consistent with the hint that the flag ends with a dot ., since prolog statements end with a dot. So we run the program: We have to insert a password. After some testing, we see that some input (e.g. X.), does result in a WiN text and others do result in LOSE. However, if you type in a multiline input, the program breaks and you are greeted with a prolog interpreter message: Pressing Tab twice, we see several proc

## Objective

Reproduce the documented solution for Boston Key Party CTF 2015: Wellington and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up
- Write-up (command 2)
- Write-up (command 3)

## Tools

python, strings, file

## Phases

### analysis: Write-up

by polym This writeup is similar and somewhat based on this remote writeup. After finding out that we are given an ELF file, We first use strings and grep to find suspicious strings: We see that there are Prolog files, probably from a Gnu Prolog variant implementation. This is also consistent with the hint that the flag ends with a dot ., since prolog statements end with a dot. So we run the program: We have to insert a password. After some testing, we see that some input (e.g. X.), does result

```bash
strings -a troll_log.<REDACTED_HASH> | igrep flag
flag_value
prolog_flag
$use_flag
/home/diaz/GP/src/src/BipsPl/flag.pl
current_prolog_flag
set_prolog_flag
flag_c.c
```

**Expected:** [...]
| ?- decrypt("[QeZag^VQZShWQgeWVQSe]ZW^^Q[`efWSV", X).

X = [105,95,115,104,111,117,108,100,95,104,97,118,101,95,117,115,101,100,95,97,115,107,104,101,108,108,95,105,110,115,116,101,97,100]

### analysis: Write-up (command 2)

by polym This writeup is similar and somewhat based on this remote writeup. After finding out that we are given an ELF file, We first use strings and grep to find suspicious strings: We see that there are Prolog files, probably from a Gnu Prolog variant implementation. This is also consistent with the hint that the flag ends with a dot ., since prolog statements end with a dot. So we run the program: We have to insert a password. After some testing, we see that some input (e.g. X.), does result

```bash
chmod u+x troll_log.4643d195d55746aa180abf7144909677
./troll_log.4643d195d55746aa180abf7144909677
BKP 2015 - Troll_log
Password:
```

**Expected:** [...]
| ?- decrypt("[QeZag^VQZShWQgeWVQSe]ZW^^Q[`efWSV", X).

X = [105,95,115,104,111,117,108,100,95,104,97,118,101,95,117,115,101,100,95,97,115,107,104,101,108,108,95,105,110,115,116,101,97,100]

### analysis: Write-up (command 3)

by polym This writeup is similar and somewhat based on this remote writeup. After finding out that we are given an ELF file, We first use strings and grep to find suspicious strings: We see that there are Prolog files, probably from a Gnu Prolog variant implementation. This is also consistent with the hint that the flag ends with a dot ., since prolog statements end with a dot. So we run the program: We have to insert a password. After some testing, we see that some input (e.g. X.), does result

```bash
./troll_log.4643d195d55746aa180abf7144909677
BKP 2015 - Troll_log
Password: No
Pe
.

system_error(cannot_catch_throw(error(syntax_error('user_input:2 (char:1) expression expected'),read/1)))
warning: /home/jvoisin/prez/BKP2015/main.pl:19: user directive failed
GNU Prolog 1.3.0
By Daniel Diaz
Copyright (C) 1999-2007 Daniel Diaz
| ?-
```

**Expected:** [...]
| ?- decrypt("[QeZag^VQZShWQgeWVQSe]ZW^^Q[`efWSV", X).

X = [105,95,115,104,111,117,108,100,95,104,97,118,101,95,117,115,101,100,95,97,115,107,104,101,108,108,95,105,110,115,116,101,97,100]

## Source

- Repository: `ctfs/write-ups-2015`
- Path: `boston-key-party-2015/reversing/wellington/README.md`
- Commit: `172d7cf5cfc238804e127e299868365bec1c19ee`
- URL: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/boston-key-party-2015/reversing/wellington/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
