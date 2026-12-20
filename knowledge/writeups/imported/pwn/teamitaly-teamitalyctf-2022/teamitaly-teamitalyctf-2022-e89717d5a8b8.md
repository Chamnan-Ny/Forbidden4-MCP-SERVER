# TeamItaly CTF 2022

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-1045BEF655722849`
> Repository: TeamItaly/TeamItalyCTF-2022
> Original path: Goland/README.md
> Source: https://github.com/TeamItaly/TeamItalyCTF-2022/blob/56f6d1c2a951132080269782c451692150518d44/Goland/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `general`
**Platform:** TeamItalyCTF 2022
**Difficulty:** 

## Description

The challenge was written in Go, statically compiled, stripped and without debug information. The binary presents questions, which the correct combination of answers will print the flag (multiple solution exists)

## Concept

The challenge was written in Go, statically compiled, stripped and without debug information. The binary presents questions, which the correct combination of answers will print the flag (multiple solution exists)

## Objective

Reproduce the documented solution for TeamItaly CTF 2022 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1

## Tools

python, pwntools, strings, ghidra

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```python
#!/bin/env python3
from pwn import remote, log
import re
import os

# Host and port
HOST = os.environ.get("HOST", "alice-in-goland.challs.teamitaly.eu")
PORT = int(os.environ.get("PORT", 15006))

# Retrieve flag from remote service
flag_re_syn = "(<REDACTED_FLAG>)"
flag_regex = re.compile(flag_re_syn)

# Solution to the maze
path = "aaaccececeddeaceccebccaadaace"

with remote(HOST, PORT) as r:
    p = log.progress("retrieving flag")

    for move in path:
        r.clean()
        r.sendline(move.encode())

    msg = r.recvallS()

    flag = flag_regex.findall(msg)

    if flag:
        p.success("success!")
        log.info(flag[0])
    else:
        p.failure("the service might not work properly")
```

## Source

- Repository: `TeamItaly/TeamItalyCTF-2022`
- Path: `Goland/README.md`
- Commit: `56f6d1c2a951132080269782c451692150518d44`
- URL: https://github.com/TeamItaly/TeamItalyCTF-2022/blob/56f6d1c2a951132080269782c451692150518d44/Goland/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
