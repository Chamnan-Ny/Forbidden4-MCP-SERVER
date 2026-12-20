---
id: challenge-walkthrough-56e9c5
name: Walkthrough (9fcb1d)
description: 1,Recon It is clear that service Microsoft Windows RPC and FMTP is opened. Firstly, when we check the service of port 8500, we would redirect to this page Then we can find the interesting page /CFIDE/administrator It gives us the version of this service: ADOBE COLDFUSION 8 That means we can try to search the exploit of that from exploit-db. Adobe ColdFusion 8 - Remote Command Execution (RCE) That looks like a perfect one for us to get the shell. Then when we run the exploit script and we can get the shell as tolis 2, shell as SYSTEM Given the complete lack of hotfixes, this is likely vulnerabl
category: misc
triggers: [walkthrough, general, ctf 11]
tools: [netcat, python, file, radare2]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: jesusgavancho-ctf11-6aeda386a088
source_type: challenge
version: 1.0.0
level: technique
depends_on: [misc-category-overview]
references: [skill:misc-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Walkthrough

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-ctf11-6aeda386a088.json` (`TECH-3729850A49DBF357`)
**Source validation:** `imported`

## When to use

- Walkthrough
- general
- CTF 11

## Steps

### 1. Documented command 1

Run the documented command 1 and inspect its output.

**Expected:** PORT STATE SERVICE VERSION 135/tcp open msrpc Microsoft Windows RPC 8500/tcp open fmtp? 49154/tcp open msrpc Microsoft Windows RPC Service Info: OS: Windows; CPE: cpe:/o:microsoft:windows

### 2. Documented command 2

Run the documented command 2 and inspect its output. Documented artifact: Host Name: ARCTIC OS Name: Microsoft Windows Server 2008 R2 Standard OS Version: 6.1.7600 N/A Build 7600 OS Manufacturer: Microsoft Corporation OS Configuration: Standalone Server OS Build Type: Multiprocessor Free Registered Owner: Windows User System Type: x64-based PC

### 3. Documented command 3

Run the documented command 3 and inspect its output.

**Expected:** [*] initiating winsploit version 3.3... [*] database file detected as xls or xlsx based on extension [*] attempting to read from the systeminfo input file [+] systeminfo input file read successfully (ascii) [*] querying database file for potential vulnerabilities [*] comparing the 0 hotfix(es) against the 197 potential bulletins(s) with a database of 137 known exploits [*] there are now 197 remaining vulns [+] [E] exploitdb PoC, [M] Metasploit module, [*] missing bulletin [+] windows version ide

### 4. Documented command 4

Run the documented command 4 and inspect its output. Documented artifact: MS10-047 MS10-059 MS10-061 MS10-073 MS11-011 MS13-005

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
