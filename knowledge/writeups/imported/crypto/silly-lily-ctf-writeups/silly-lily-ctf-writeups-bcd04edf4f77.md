# Files

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-16DBE7558BBB1096`
> Repository: silly-lily/CTF-Writeups
> Original path: 2023_Cyber_Apocalypse/crypto/SmallStEps/challenge.md
> Source: https://github.com/silly-lily/CTF-Writeups/blob/052e8f003ca8db06134b81e7b776fc086280b930/2023_Cyber_Apocalypse/crypto/SmallStEps/challenge.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `rsa`
**Platform:** when you click the spawn button. For example:
**Difficulty:** 

## Description

You can use nc with the IP and PORT provided by our platform when you click the spawn button. For example:

## Concept

Reproduce the documented solution for Files and recover the flag.

## Objective

Reproduce the documented solution for Files and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 3/3 snippets parsed; none executed.

## Indicators

- Method 1: nc
- Option 1: Local connection
- Option 2: Remote connection

## Tools

netcat, python, pwntools

## Phases

### analysis: Method 1: nc

You can use nc with the IP and PORT provided by our platform when you click the spawn button. For example:

```bash
nc {target_ip} 4387
```

### analysis: Option 1: Local connection

If you run the following command: The script will try to find a server.py script in the current directory and interact with the process locally.

```bash
python3 solver.py
```

### analysis: Option 2: Remote connection

If you run the script with the REMOTE flag, you can specify a remote HOST to connect to. For example: This will attempt to connect to the specified HOST and interact with it.

```bash
python3 solver.py REMOTE HOST={target_ip}:4387
```

## Source

- Repository: `silly-lily/CTF-Writeups`
- Path: `2023_Cyber_Apocalypse/crypto/SmallStEps/challenge.md`
- Commit: `052e8f003ca8db06134b81e7b776fc086280b930`
- URL: https://github.com/silly-lily/CTF-Writeups/blob/052e8f003ca8db06134b81e7b776fc086280b930/2023_Cyber_Apocalypse/crypto/SmallStEps/challenge.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
