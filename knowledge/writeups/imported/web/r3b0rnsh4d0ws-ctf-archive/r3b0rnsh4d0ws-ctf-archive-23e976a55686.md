# Arachne's Web - CTF Challenge

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-7FAF1A20478D547E`
> Repository: r3b0rnsh4d0ws/ctf-archive
> Original path: self-authored/web/arachne-web/README.md
> Source: https://github.com/r3b0rnsh4d0ws/ctf-archive/blob/554b7511a5aaaa12143fbda0dd6c65a093ca81ad/self-authored/web/arachne-web/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `file_upload`
**Platform:** CTF Archive
**Difficulty:** 

## Description

Difficulty: Insane / Expert+ Category: Multi-Stage (Crypto + RE + Web + Forensics + Pwn) Flag format: <REDACTED_FLAG> Arachne's Web is a multi-stage CTF challenge combining five distinct exploitation vectors. Players must unravel each strand of the labyrinth to extract five 8-character hex fragments and combine them into the complete flag.

## Concept

Difficulty: Insane / Expert+ Category: Multi-Stage (Crypto + RE + Web + Forensics + Pwn) Flag format: <REDACTED_FLAG> Arachne's Web is a multi-stage CTF challenge combining five distinct exploitation vectors. Players must unravel each strand of the labyrinth to extract five 8-character hex fragments and combine them into the complete flag.

## Objective

Reproduce the documented solution for Arachne's Web - CTF Challenge and recover the flag.

## Prerequisites

- Python 3.8+ Flask (pip install flask pyjwt) Wireshark/tshark (for forensics) gcc (for pwn challenge compilation) Python scapy (for pcap analysis) Install: pip install flask pyjwt scapy

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Deploy the Challenge
- Flag Validation
- Regenerate All Challenge Files
- Test the Web Challenge

## Tools

python, file, wireshark, tshark, pycryptodome

## Phases

### analysis: Deploy the Challenge

Perform the documented Deploy the Challenge step.

```bash
# 1. Install dependencies
pip install flask pyjwt scapy

# 2. Start the web challenge server
python src/web_challenge.py
# Server runs on http://0.0.0.0:9000

# 3. (Optional) Compile the pwn challenge
gcc -o dist/vault_daemon dist/vault_daemon.c -no-pie -z execstack -fno-stack-protector
```

### flag_recovery: Flag Validation

The complete flag is: Each fragment: c7a9f2e1 - From crypto analysis 4b2a8f1c - From VM execution 4f9c2e87 - From web exploitation 9d3e7a2f - From forensics analysis 5a8f3c2d - From binary exploitation

Documented artifact:
<REDACTED_FLAG>

### analysis: Regenerate All Challenge Files

This will regenerate all challenge artifacts with new random fragments and keys.

```bash
python generate_all.py
```

### analysis: Test the Web Challenge

Perform the documented Test the Web Challenge step.

```bash
python src/web_challenge.py
# Visit http://localhost:9000
```

### exploitation: Verify Solutions

Perform the documented Verify Solutions step.

```bash
python generate_all.py  # Shows all fragments
python -c "from generate_all import validate_flag; print(validate_flag('<REDACTED_FLAG>'))"
```

## Source

- Repository: `r3b0rnsh4d0ws/ctf-archive`
- Path: `self-authored/web/arachne-web/README.md`
- Commit: `554b7511a5aaaa12143fbda0dd6c65a093ca81ad`
- URL: https://github.com/r3b0rnsh4d0ws/ctf-archive/blob/554b7511a5aaaa12143fbda0dd6c65a093ca81ad/self-authored/web/arachne-web/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
