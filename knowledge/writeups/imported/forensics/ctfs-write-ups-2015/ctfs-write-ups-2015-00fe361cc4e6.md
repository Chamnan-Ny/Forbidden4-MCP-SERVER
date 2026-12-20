# ASIS Cyber Security Contest 2015: particles

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-32C46A2F95FF3541`
> Repository: ctfs/write-ups-2015
> Original path: asis-finals-ctf-2015/forensic/particles/README.md
> Source: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/asis-finals-ctf-2015/forensic/particles/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `network_forensics`
**Platform:** Asis Finals CTF 2015
**Difficulty:** 

## Description

by polym This writeup is based on following writups: We are given a xz compressed tar archive that we extract using unxz and tar xvf to find a tcpdump capture file: Opening the pcap using wireshark reveals that zsync was used to transfer files between two machines. The header of each zsync request and response looks like this: We can see a SHA-1 hashsum of the file transferred. All in all, 6 files have been transmitted: Searching for these hashsums we finally find a malware analysis result that contains a screenshot with the flag: The flag is <REDACTED_FLAG>. The actual and intended solution is to reassemble the files transmitted as this writeup describes and run one o

## Concept

by polym This writeup is based on following writups: We are given a xz compressed tar archive that we extract using unxz and tar xvf to find a tcpdump capture file: Opening the pcap using wireshark reveals that zsync was used to transfer files between two machines. The header of each zsync request and response looks like this: We can see a SHA-1 hashsum of the file transferred. All in all, 6 files have been transmitted: Searching for these hashsums we finally find a malware analysis result that contains a screenshot with the flag: The flag is <REDACTED_FLAG>. The actual and intended solution is to reassemble the files transmitted as this writeup describes and run one o

## Objective

Reproduce the documented solution for ASIS Cyber Security Contest 2015: particles and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up
- Write-up (command 2)

## Tools

strings, file, wireshark, tcpdump

## Phases

### analysis: Write-up

by polym This writeup is based on following writups: We are given a xz compressed tar archive that we extract using unxz and tar xvf to find a tcpdump capture file: Opening the pcap using wireshark reveals that zsync was used to transfer files between two machines. The header of each zsync request and response looks like this: We can see a SHA-1 hashsum of the file transferred. All in all, 6 files have been transmitted: Searching for these hashsums we finally find a malware analysis result that

```bash
file particles.pcap
particles.pcap: tcpdump capture file (little-endian) - version 2.4 (Ethernet, capture length 262144)
```

**Expected:** reveals that zsync was used to transfer files between two machines.

### analysis: Write-up (command 2)

by polym This writeup is based on following writups: We are given a xz compressed tar archive that we extract using unxz and tar xvf to find a tcpdump capture file: Opening the pcap using wireshark reveals that zsync was used to transfer files between two machines. The header of each zsync request and response looks like this: We can see a SHA-1 hashsum of the file transferred. All in all, 6 files have been transmitted: Searching for these hashsums we finally find a malware analysis result that

```bash
strings particles.pcap | grep SHA-1
SHA-1: 9be3800b49e84e0c014852977557f21bcde2a775
SHA-1: e227c6d298358d53374decb9feaacb463717e2d9
SHA-1: 2d27f6e5bafdf23c7a964a325ebf3a5ee9ca4b18
SHA-1: 8f1fa762c3bf865d0298e7a8fd3640c606962122
SHA-1: 7e05370d87196157bc35f920d7fcf27668f8e8af
SHA-1: e8c7d65370947b40418af55bdc0f65e06b7b0c59
```

**Expected:** reveals that zsync was used to transfer files between two machines.

## Source

- Repository: `ctfs/write-ups-2015`
- Path: `asis-finals-ctf-2015/forensic/particles/README.md`
- Commit: `172d7cf5cfc238804e127e299868365bec1c19ee`
- URL: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/asis-finals-ctf-2015/forensic/particles/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
