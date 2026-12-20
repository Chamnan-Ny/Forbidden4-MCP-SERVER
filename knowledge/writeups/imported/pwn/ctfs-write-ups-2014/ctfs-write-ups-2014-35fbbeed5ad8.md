# Ghost in the Shellcode 2015 teaser: Citadel

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-B3971588CCBBB6E1`
> Repository: ctfs/write-ups-2014
> Original path: ghost-in-the-shellcode-2015-teaser/citadel/README.md
> Source: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/ghost-in-the-shellcode-2015-teaser/citadel/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `shellcode`
**Platform:** Ghost In The Shellcode 2015 Teaser
**Difficulty:** 

## Description

(TODO) Locally, run solve.py after changing the server_ip and server_port variables: But before that, start listening on the IP/port you specified in solve.py. When solve.py runs, the flag is sent there. The flag is <REDACTED_FLAG>.

## Concept

(TODO) Locally, run solve.py after changing the server_ip and server_port variables: But before that, start listening on the IP/port you specified in solve.py. When solve.py runs, the flag is sent there. The flag is <REDACTED_FLAG>.

## Objective

Reproduce the documented solution for Ghost in the Shellcode 2015 teaser: Citadel and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up
- Write-up (command 2)

## Tools

netcat, python, file

## Phases

### analysis: Write-up

(TODO) Locally, run solve.py after changing the server_ip and server_port variables: But before that, start listening on the IP/port you specified in solve.py. When solve.py runs, the flag is sent there. The flag is <REDACTED_FLAG>.

```bash
python solve.py
[+] Opening connection to citadel.2015.ghostintheshellcode.com on port 5060: OK
memcmp at: 0x00007faa50223ae0
system at: 0x00007faa50109530
Flag should be on its way!
[*] Closed connection to citadel.2015.ghostintheshellcode.com port 5060
```

### analysis: Write-up (command 2)

(TODO) Locally, run solve.py after changing the server_ip and server_port variables: But before that, start listening on the IP/port you specified in solve.py. When solve.py runs, the flag is sent there. The flag is <REDACTED_FLAG>.

```bash
nc -vlp 9001
listening on [any] 9001 ...
connect to [{target_ip}] from ec2-54-83-45-212.compute-1.amazonaws.com [{target_ip}] 51867
<REDACTED_FLAG>
```

## Source

- Repository: `ctfs/write-ups-2014`
- Path: `ghost-in-the-shellcode-2015-teaser/citadel/README.md`
- Commit: `b02bcbb2737907dd0aa39c5d4df1d1e270958f54`
- URL: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/ghost-in-the-shellcode-2015-teaser/citadel/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
