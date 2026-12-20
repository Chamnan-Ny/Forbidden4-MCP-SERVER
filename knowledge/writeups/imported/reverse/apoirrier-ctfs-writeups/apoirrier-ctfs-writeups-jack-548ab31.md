# JACK

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-CF6E816FD899F5DA`
> Repository: apoirrier/CTFs-writeups
> Original path: DarkCTF2020/Reversing/JACK.md
> Source: https://github.com/apoirrier/CTFs-writeups/blob/ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc/DarkCTF2020/Reversing/JACK.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** DarkCTF 2020
**Difficulty:** 

## Description

By executing the file, we are prompted to give a password. Let's dissassemble the binary with Ghidra to understand what is the password. After the Enter your key prompt, we understand from the code that we need to enter a 16 character key. Then this key undertakes quite a lot of complicated modifications, before being compared to static values. This is a perfect exemple where symbolic execution will help us to find the flag.

## Concept

Reproduce the documented solution for JACK and recover the flag.

## Objective

Reproduce the documented solution for JACK and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 0/1 snippets parsed; none executed.

## Indicators

- Solution

## Tools

python, file, ghidra

## Phases

### exploitation: Solution

Let's use angr to find the password. After 1.5s of waiting, we get back the following string: n0_5ymb\xf0l1c,3x30. The \xf0 is not printable, but maybe another character is valid? It's probably an 0, so I just run the program with n0_5ymb0l1c,3x30 as input. It works, here is the flag. Flag: <REDACTED_FLAG>

```python
#!/usr/bin/env python3
import angr, time, claripy

BINARY='./jack'
OUTFILE='out'
t=time.time()
proj = angr.Project(BINARY, auto_load_libs=False)
print(proj.arch)
print(proj.filename)
print("Entry: 0x%x" % proj.entry)

password = "flag", 8*16)
state = proj.factory.entry_state(args=[BINARY, OUTFILE], stdin=password)
simgr = proj.factory.simulation_manager(state)
simgr.explore(find=lambda s: b"Good Work!" in s.posix.dumps(1), avoid=lambda s: b"Try harder" in s.posix.dumps(1))

print(simgr.found[0].posix.dumps(0))
print(time.time() - t, "seconds")
```

## Source

- Repository: `apoirrier/CTFs-writeups`
- Path: `DarkCTF2020/Reversing/JACK.md`
- Commit: `ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc`
- URL: https://github.com/apoirrier/CTFs-writeups/blob/ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc/DarkCTF2020/Reversing/JACK.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
