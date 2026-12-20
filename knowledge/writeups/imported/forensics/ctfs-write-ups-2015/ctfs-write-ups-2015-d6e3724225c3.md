# Nuit du Hack Quals CTF 2015: Bpythonastic

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-0743B27E16026E0F`
> Repository: ctfs/write-ups-2015
> Original path: nuit-du-hack-ctf-quals-2015/forensic/bpythonastic/README.md
> Source: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/nuit-du-hack-ctf-quals-2015/forensic/bpythonastic/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `memory_forensics`
**Platform:** Nuit Du Hack CTF Quals 2015
**Difficulty:** 

## Description

by polym This writeup is based on a writeup by capturetheswag. After extracting the gzipped tar using tar xvf Bpythonastic.tar.gz, we get another tar Bpythonastic.tar that contains a 1.3GB file named chall.raw. This file seems to be an ELF at first: But it most likeley is a memory dump that begins with an ELF file. Some writeups used memory recovery /forensics tools like volatility to analyze the dump further. However, the easiest solution is to apply strings to the memory dump and search for strings like flag, python and challenge: Looks like python code. We search the output of strings -a chall.raw for the complete python code to see this: We decode the base64 encoded string KGljaGFsbApDaG

## Concept

by polym This writeup is based on a writeup by capturetheswag. After extracting the gzipped tar using tar xvf Bpythonastic.tar.gz, we get another tar Bpythonastic.tar that contains a 1.3GB file named chall.raw. This file seems to be an ELF at first: But it most likeley is a memory dump that begins with an ELF file. Some writeups used memory recovery /forensics tools like volatility to analyze the dump further. However, the easiest solution is to apply strings to the memory dump and search for strings like flag, python and challenge: Looks like python code. We search the output of strings -a chall.raw for the complete python code to see this: We decode the base64 encoded string KGljaGFsbApDaG

## Objective

Reproduce the documented solution for Nuit du Hack Quals CTF 2015: Bpythonastic and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up
- Write-up (command 2)
- Write-up (command 3)

## Tools

python, strings, file, volatility

## Phases

### analysis: Write-up

by polym This writeup is based on a writeup by capturetheswag. After extracting the gzipped tar using tar xvf Bpythonastic.tar.gz, we get another tar Bpythonastic.tar that contains a 1.3GB file named chall.raw. This file seems to be an ELF at first: But it most likeley is a memory dump that begins with an ELF file. Some writeups used memory recovery /forensics tools like volatility to analyze the dump further. However, the easiest solution is to apply strings to the memory dump and search for st

```bash
+bash-4.3$ file chall.raw
chall.raw: ELF 64-bit LSB core file x86-64, version 1 (SYSV)
```

**Expected:** output of strings -a chall.

### analysis: Write-up (command 2)

by polym This writeup is based on a writeup by capturetheswag. After extracting the gzipped tar using tar xvf Bpythonastic.tar.gz, we get another tar Bpythonastic.tar that contains a 1.3GB file named chall.raw. This file seems to be an ELF at first: But it most likeley is a memory dump that begins with an ELF file. Some writeups used memory recovery /forensics tools like volatility to analyze the dump further. However, the easiest solution is to apply strings to the memory dump and search for st

```bash
strings -a chall.raw | grep -iE 'flag' | grep -i 'challenge'
>>> flag=Challenge()
>>> flag=Challenge()
>>> flag=Challenge()
flag=Challenge()
>>> flag=Challenge()
>>> flag=Challenge()
flag=Challenge()
flag=Challenge()
flag=Challenge()
flag=Challenge()
flag=Challenge()
flag=Challenge()
```

**Expected:** output of strings -a chall.

### analysis: Write-up (command 3)

by polym This writeup is based on a writeup by capturetheswag. After extracting the gzipped tar using tar xvf Bpythonastic.tar.gz, we get another tar Bpythonastic.tar that contains a 1.3GB file named chall.raw. This file seems to be an ELF at first: But it most likeley is a memory dump that begins with an ELF file. Some writeups used memory recovery /forensics tools like volatility to analyze the dump further. However, the easiest solution is to apply strings to the memory dump and search for st

```bash
echo 'KGljaGFsbApDaGFsbGVuZ2UKcDAKKGRwMQpTJ2ZsYWcnCnAyClMnYTYzOWEyMWE0YTc0NzAzZmEwNDJkNjE3NjgxYWE0NGJiNGQxYzA4YmM1ZmJmN2VmZDZiNDU1ODJiMGYwZDQwMycKcDMKc1MnaWQnCnA0CkkwCnNTJ2F1dGhvcicKcDUKUydZZ2dkcmFzaWwnCnA2CnNiLg==' | base64 --decode
(ichall
Challenge
p0
(dp1
S'flag'
p2
S'a639a21a4a74703fa042d617681aa44bb4d1c08bc5fbf7efd6b45582b0f0d403'
p3
sS'id'
p4
I0
sS'author'
p5
S'Yggdrasil'
p6
sb.
```

**Expected:** output of strings -a chall.

## Source

- Repository: `ctfs/write-ups-2015`
- Path: `nuit-du-hack-ctf-quals-2015/forensic/bpythonastic/README.md`
- Commit: `172d7cf5cfc238804e127e299868365bec1c19ee`
- URL: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/nuit-du-hack-ctf-quals-2015/forensic/bpythonastic/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
