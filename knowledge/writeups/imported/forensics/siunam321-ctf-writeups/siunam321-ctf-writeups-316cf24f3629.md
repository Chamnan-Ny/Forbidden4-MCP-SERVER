# PrintNightmare, thrice!

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-A4BE6AC2A0DD7136`
> Repository: siunam321/CTF-Writeups
> Original path: TryHackMe/PrintNightmare-thrice/README.md
> Source: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/TryHackMe/PrintNightmare-thrice/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `memory_forensics`
**Platform:** TryHackMe
**Difficulty:** 

## Description

Welcome to my another writeup! In this TryHackMe PrintNightmare, thrice! room, you'll learn: PrintNightmare forensics via WireShark, Brim, Process Monitor and more! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★★★★★☆☆☆☆☆

## Concept

Welcome to my another writeup! In this TryHackMe PrintNightmare, thrice! room, you'll learn: PrintNightmare forensics via WireShark, Brim, Process Monitor and more! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★★★★★☆☆☆☆☆

## Objective

Reproduce the documented solution for PrintNightmare, thrice! and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Question 2 - Per the PCAP, which user returns a STATUS_LOGON_FAILURE error?
- Question 3 - Which user successfully connects to an SMB share?
- Question 5 - From which remote SMB share was malicious DLL obtained? What was the path to the remote folder for the first DLL? How about the second? (format: answer,answer,answer)

## Tools

file, wireshark, dig

## Phases

### analysis: Question 2 - Per the PCAP, which user returns a STATUS_LOGON_FAILURE error?

To solve this, I'll open pcap file via WireShark: Since STATUS_LOGON_FAILURE is a SMB login failed error, we can filter SMB connections: Let's follow the TCP stream! That looks like the username! Answer: THM-PRINTNIGHT0\rjones

Documented artifact:
smb2.nt_status == 0xc000006d

### analysis: Question 3 - Which user successfully connects to an SMB share?

Again, let's filter STATUS_SUCCESS! In the first Session Setup Response, we can see there is a Session Id header, which contains the account name, domain, host: Answer: THM-PRINTNIGHT0/gentilguest

Documented artifact:
smb2.nt_status == 0x00000000

### analysis: Question 5 - From which remote SMB share was malicious DLL obtained? What was the path to the remote folder for the first DLL? How about the second? (format: answer,answer,answer)

In here, we can use this filter: This filter will find all the .dll in SMB path: We can see that the mimispool.dll looks very sussy, it sounds like mimikatz. Answer: \\printnightmare.gentilkiwi.com\print$,x64\3\mimispool.dll,W32X86\3\mimispool.dll

Documented artifact:
_path=~smb* OR _path=dce_rpc AND name=*.dll | sort ts

## Source

- Repository: `siunam321/CTF-Writeups`
- Path: `TryHackMe/PrintNightmare-thrice/README.md`
- Commit: `da3d58ac75cd60100efc9c824c55750688cd238e`
- URL: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/TryHackMe/PrintNightmare-thrice/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
