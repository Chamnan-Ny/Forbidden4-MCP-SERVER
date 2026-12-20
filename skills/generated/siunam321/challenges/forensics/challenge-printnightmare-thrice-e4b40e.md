---
id: challenge-printnightmare-thrice-e4b40e
name: PrintNightmare, thrice!
description: Welcome to my another writeup! In this TryHackMe PrintNightmare, thrice! room, you'll learn: PrintNightmare forensics via WireShark, Brim, Process Monitor and more! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★★★★★☆☆☆☆☆
category: forensics
triggers: [printnightmare thrice, memory_forensics, tryhackme, printnightmare, thrice]
tools: [file, wireshark, dig]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: siunam321-ctf-writeups-316cf24f3629
source_type: challenge
version: 1.0.0
level: technique
depends_on: [forensics-category-overview]
references: [skill:forensics-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# PrintNightmare, thrice!

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `siunam321-ctf-writeups-316cf24f3629.json` (`TECH-A4BE6AC2A0DD7136`)
**Source validation:** `imported`

## When to use

- PrintNightmare, thrice!
- memory_forensics
- TryHackMe

## Steps

### 1. Question 2 - Per the PCAP, which user returns a STATUS_LOGON_FAILURE error?

To solve this, I'll open pcap file via WireShark: Since STATUS_LOGON_FAILURE is a SMB login failed error, we can filter SMB connections: Let's follow the TCP stream! That looks like the username! Answer: THM-PRINTNIGHT0\rjones Documented artifact: smb2.nt_status == 0xc000006d

### 2. Question 3 - Which user successfully connects to an SMB share?

Again, let's filter STATUS_SUCCESS! In the first Session Setup Response, we can see there is a Session Id header, which contains the account name, domain, host: Answer: THM-PRINTNIGHT0/gentilguest Documented artifact: smb2.nt_status == 0x00000000

### 3. Question 5 - From which remote SMB share was malicious DLL obtained? What was the path to the remote folder for the first DLL? How about the second? (format: an

In here, we can use this filter: This filter will find all the .dll in SMB path: We can see that the mimispool.dll looks very sussy, it sounds like mimikatz. Answer: \\printnightmare.gentilkiwi.com\print$,x64\3\mimispool.dll,W32X86\3\mimispool.dll Documented artifact: _path=~smb* OR _path=dce_rpc AND name=*.dll | sort ts

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
