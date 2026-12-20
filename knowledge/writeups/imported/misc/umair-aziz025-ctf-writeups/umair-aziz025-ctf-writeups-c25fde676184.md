# writeups

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-B921B1C6D910336F`
> Repository: umair-aziz025/CTF_WRITEUPS
> Original path: Ramadan CTF 2026/writeups/validator_writeup.md
> Source: https://github.com/umair-aziz025/CTF_WRITEUPS/blob/6146a7dc24011d0b95b3d937eafbe2cd343c24d8/Ramadan%20CTF%202026/writeups/validator_writeup.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** Ramadan CTF 2026
**Difficulty:** 

## Description

Name: Validator Category: rev Difficulty: Medium The binary asks for a flag and checks it with an intentionally obfuscated per-byte predicate.

## Concept

Name: Validator Category: rev Difficulty: Medium The binary asks for a flag and checks it with an intentionally obfuscated per-byte predicate.

## Objective

Reproduce the documented solution for writeups and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Practical solving method (oracle)
- Flag
- Verification
- Solver script (embedded)

## Tools

python, gdb, file

## Phases

### analysis: Practical solving method (oracle)

Because the binary is not stripped, GDB can directly call zWqDapvkXfHB. The only problem is that zWqDapvkXfHB calls a very heavy obfuscation helper wstLsACQERer(). To make the solver fast, we patched wstLsACQERer in-memory to a single ret: Then we looped idx=0..67 and tested byte=0..255, selecting the value where the function returns non-zero. The full script used is in: 1. ctf/validator/gdb_solve_validator.txt

```bash
set {unsigned char}wstLsACQERer = 0xc3
```

**Expected:** returns non-zero.

### flag_recovery: Flag

âœ… Verified by running the binary in the Kali VM.

Documented artifact:
<REDACTED_FLAG>

### analysis: Verification

On Kali:

```bash
echo '<REDACTED_FLAG>' | ./validator
# => Congratulations! You found the correct flag.
```

### exploitation: Solver script (embedded)

This is the exact GDB oracle script used to recover the flag byte-by-byte:

```bash
set pagination off
file /home/kali/validator
start
# speed: skip heavy obfuscation helper (safe for oracle use)
set {unsigned char}wstLsACQERer = 0xc3
python
import gdb
import re

N = 68
sol = [None] * N
amb = {}

for idx in range(N):
  cands = []
  for b in range(256):
    ret = int(gdb.parse_and_eval(f"(int)zWqDapvkXfHB({b},{idx})"))
    if ret != 0:
      cands.append(b)
  if len(cands) == 1:
    sol[idx] = cands[0]
  else:
    amb[idx] = cands

print('N =', N)
print('ambiguous indices =', len(amb))
for i, (idx, cands) in enumerate(sorted(amb.items())[:20]):
  print(f'idx {idx}: count={len(cands)} sample={cands[:20]}')

# Resolve ambiguities with printable/flag heuristics
common = set(b"abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789{}_-")
for idx, cands in amb.items():
  printable = [b for b in cands if 32 <= b < 127]
  common_print = [b for b in printable if b in common]
  if len(common_print) == 1:
    sol[idx] = common_print[0]
  elif len(printable) == 1:
    sol[idx] = printable[0]
  elif common_print:
    sol[idx] = common_print[0]
  elif printable:
    sol[idx] = printable[0]
  else:
    sol[idx] = cands[0]

out = bytes(sol)
text = out.decode('latin1', errors='replace')
print('candidate_text=', text)
print('candidate_hex =', out.hex())
m = re.search(r"VBD\{[^\}]*\}", text)
print('flag_match    =', m.group(0) if m else None)
end
quit
```

## Source

- Repository: `umair-aziz025/CTF_WRITEUPS`
- Path: `Ramadan CTF 2026/writeups/validator_writeup.md`
- Commit: `6146a7dc24011d0b95b3d937eafbe2cd343c24d8`
- URL: https://github.com/umair-aziz025/CTF_WRITEUPS/blob/6146a7dc24011d0b95b3d937eafbe2cd343c24d8/Ramadan%20CTF%202026/writeups/validator_writeup.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
