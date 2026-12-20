# ElMundo

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-2F770F0FBF67A343`
> Repository: silly-lily/CTF-Writeups
> Original path: 2024_HackTheBooCTF/pwn/ElMundo/README.md
> Source: https://github.com/silly-lily/CTF-Writeups/blob/052e8f003ca8db06134b81e7b776fc086280b930/2024_HackTheBooCTF/pwn/ElMundo/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `general`
**Platform:** 2024 HackTheBooCTF
**Difficulty:** 

## Description

You may not control time, but you can certainly control the flow of your program! Use your stand to bend it to your will! Challenge File: solver.py

## Concept

Reproduce the documented solution for ElMundo and recover the flag.

## Objective

Reproduce the documented solution for ElMundo and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 1/2 snippets parsed; none executed.

## Indicators

- Flag
- Flag (command 2)

## Tools

netcat, python, file

## Phases

### flag_recovery: Flag

We use the solver.py challenge file to interact with the server. We make sure the program isn't running locally and update the IP and Port to match the challenge IP and Port: Lastly we change the offset and return address:

```python
# solver.py
LOCAL = False

...

IP   = str(sys.argv[1]) if len(sys.argv) >= 2 else '{CHALLENGE IP}'
PORT = int(sys.argv[2]) if len(sys.argv) >= 3 else {CHALLENGE PORT}
```

### flag_recovery: Flag (command 2)

We use the solver.py challenge file to interact with the server. We make sure the program isn't running locally and update the IP and Port to match the challenge IP and Port: Lastly we change the offset and return address:

```python
# solver.py
nbytes = 56
read_flag_addr = 0x4016b7
```

## Source

- Repository: `silly-lily/CTF-Writeups`
- Path: `2024_HackTheBooCTF/pwn/ElMundo/README.md`
- Commit: `052e8f003ca8db06134b81e7b776fc086280b930`
- URL: https://github.com/silly-lily/CTF-Writeups/blob/052e8f003ca8db06134b81e7b776fc086280b930/2024_HackTheBooCTF/pwn/ElMundo/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
