# solve

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-09F53E0B9C91A4B6`
> Repository: project-sekai-ctf/sekaictf-2024
> Original path: blockchains/ibennto/dist/solve/solve.py
> Source: https://github.com/project-sekai-ctf/sekaictf-2024/blob/e7c9183860a846dd2c4e0d1fd5d5a1fe468e1244/blockchains/ibennto/dist/solve/solve.py
> License: GPL
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Sekaictf 2024
**Difficulty:** 

## Description

sample solve script to interface with the server if you don't know what this is doing, look at server code and also sol-ctf-framework read_instruction: https://github.com/otter-sec/sol-ctf-framework/blob/rewrite-v2/src/lib.rs#L237 feel free to change the accounts and ix data etc. to whatever you want

## Concept

sample solve script to interface with the server if you don't know what this is doing, look at server code and also sol-ctf-framework read_instruction: https://github.com/otter-sec/sol-ctf-framework/blob/rewrite-v2/src/lib.rs#L237 feel free to change the accounts and ix data etc. to whatever you want

## Objective

Use the documented solve script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- solve
- miscellaneous

## Tools

pwntools

## Phases

### analysis: Review the documented script

sample solve script to interface with the server if you don't know what this is doing, look at server code and also sol-ctf-framework read_instruction: https://github.com/otter-sec/sol-ctf-framework/blob/rewrite-v2/src/lib.rs#L237 feel free to change the accounts and ix data etc. to whatever you want

**Expected:** The script's inputs and assumptions match the target.

### exploitation: solve

Run the documented solve script with challenge-specific values.

```python
# sample solve script to interface with the server
import pwn

# if you don't know what this is doing, look at server code and also sol-ctf-framework read_instruction:
# https://github.com/otter-sec/sol-ctf-framework/blob/rewrite-v2/src/lib.rs#L237
# feel free to change the accounts and ix data etc. to whatever you want
account_metas = [
    ("program", "-r"),  # read only
    ("data account", "-w"),  # writable
    ("user", "sw"),  # signer + writable
    ("user data", "sw"),
    ("system program", "-r"),
]
instruction_data = b"placeholder"

HOST = "ibennto.chals.sekai.team"
PORT = 1337
p = pwn.remote(HOST, PORT, ssl=True)

with open("Solve.so", "rb") as f:
    solve = f.read()

p.sendlineafter(b"program pubkey: \n", b"So1bCJvDc3p3PoqbVB33h4qyHrPzikCeDfQ5kpAmjV6")
p.sendlineafter(b"program len: \n", str(len(solve)).encode())
p.send(solve)

accounts = {}
for l in p.recvuntil(b"num accounts: \n", drop=True).strip().split(b"\n"):
    [name, pubkey] = l.decode().split(": ")
    accounts[name] = pubkey

p.sendline(str(len(account_metas)).encode())
for name, perms in account_metas:
    p.sendline(f"{perms} {accounts[name]}".encode())
p.sendlineafter(b"ix len: \n", str(len(instruction_data)).encode())
p.send(instruction_data)

p.interactive()
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `project-sekai-ctf/sekaictf-2024`
- Path: `blockchains/ibennto/dist/solve/solve.py`
- Commit: `e7c9183860a846dd2c4e0d1fd5d5a1fe468e1244`
- URL: https://github.com/project-sekai-ctf/sekaictf-2024/blob/e7c9183860a846dd2c4e0d1fd5d5a1fe468e1244/blockchains/ibennto/dist/solve/solve.py

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
