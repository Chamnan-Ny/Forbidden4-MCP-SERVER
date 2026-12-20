# dist

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-290A5ABEA6724C4C`
> Repository: project-sekai-ctf/sekaictf-2023
> Original path: misc/play-for-free/dist/solve.py
> Source: https://github.com/project-sekai-ctf/sekaictf-2023/blob/4dc0f1fb2836c64b3a502e2538ba32530996b8c9/misc/play-for-free/dist/solve.py
> License: GPL
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Sekaictf 2023
**Difficulty:** 

## Description

sample solve script to interface with the server feel free to change this

## Concept

sample solve script to interface with the server feel free to change this

## Objective

Use the documented dist script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- dist
- miscellaneous

## Tools

pwntools

## Phases

### analysis: Review the documented script

sample solve script to interface with the server feel free to change this

**Expected:** The script's inputs and assumptions match the target.

### exploitation: dist

Run the documented dist script with challenge-specific values.

```python
# sample solve script to interface with the server
import pwn

# feel free to change this
account_metas = [
    ("program", "-r"),  # read only
    ("data account", "-w"), # writable
    ("user", "sw"), # signer + writable
    ("user data", "sw"),
    ("system program", "-r"),
]
instruction_data = b"placeholder"

p = pwn.remote("0.0.0.0", 8080)

with open("solve.so", "rb") as f:
    solve = f.read()

p.sendlineafter(b"program pubkey: \n", b"placeholder")
p.sendlineafter(b"program len: \n", str(len(solve)).encode())
p.send(solve)

accounts = {}
for l in p.recvuntil(b"num accounts: \n", drop=True).strip().split(b"\n"):
    [name, pubkey] = l.decode().split(": ")
    accounts[name] = pubkey

p.sendline(str(len(account_metas)).encode())
for (name, perms) in account_metas:
    p.sendline(f"{perms} {accounts[name]}".encode())
p.sendlineafter(b"ix len: \n", str(len(instruction_data)).encode())
p.send(instruction_data)

p.interactive()
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `project-sekai-ctf/sekaictf-2023`
- Path: `misc/play-for-free/dist/solve.py`
- Commit: `4dc0f1fb2836c64b3a502e2538ba32530996b8c9`
- URL: https://github.com/project-sekai-ctf/sekaictf-2023/blob/4dc0f1fb2836c64b3a502e2538ba32530996b8c9/misc/play-for-free/dist/solve.py

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
