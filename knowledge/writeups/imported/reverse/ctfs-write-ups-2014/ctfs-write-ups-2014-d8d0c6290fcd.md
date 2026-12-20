# CSAW CTF 2014: wololo

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-3EA1362EB8D26EFF`
> Repository: ctfs/write-ups-2014
> Original path: csaw-ctf-2014/wololo/README.md
> Source: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/csaw-ctf-2014/wololo/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** CSAW CTF 2014
**Difficulty:** 

## Description

Let’s run the command provided in the challenge description. Okay, let’s store the above Python script to a file named wololo_x.py and try to submit a random test file to the server: The server responds: (TODO)

## Concept

Let’s run the command provided in the challenge description. Okay, let’s store the above Python script to a file named wololo_x.py and try to submit a random test file to the server: The server responds: (TODO)

## Objective

Reproduce the documented solution for CSAW CTF 2014: wololo and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up
- Write-up (command 2)

## Tools

netcat, python, file

## Phases

### analysis: Write-up

Let’s run the command provided in the challenge description. Okay, let’s store the above Python script to a file named wololo_x.py and try to submit a random test file to the server: The server responds: (TODO)

```bash
nc {target_ip} 2510

I'm ready to accept your input file!

Run this with: python wololo_x.py hostname port file_to_submit

#!/usr/bin/env python

import sys, socket, struct
s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
s.connect((sys.argv[1], int(sys.argv[2])))
print s.recv(1024)

contents = open(sys.argv[3], "rb").read()
s.send(struct.pack("<I", len(contents)) + contents)

print "The challenge server says: ", s.recv(1024)
```

**Expected:** The challenge server says:  Sorry, your file did not pass all the checks.

### analysis: Write-up (command 2)

Let’s run the command provided in the challenge description. Okay, let’s store the above Python script to a file named wololo_x.py and try to submit a random test file to the server: The server responds: (TODO)

```bash
python wololo_x.py {target_ip} 2510 some-random-test-file
```

**Expected:** The challenge server says:  Sorry, your file did not pass all the checks.

## Source

- Repository: `ctfs/write-ups-2014`
- Path: `csaw-ctf-2014/wololo/README.md`
- Commit: `b02bcbb2737907dd0aa39c5d4df1d1e270958f54`
- URL: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/csaw-ctf-2014/wololo/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
