# CSAW QUALS 2015: transfer-100

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-D55369D5A6B2F18D`
> Repository: ctfs/write-ups-2015
> Original path: csaw-ctf-2015/forensics/transfer-100/README.md
> Source: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/csaw-ctf-2015/forensics/transfer-100/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `network_forensics`
**Platform:** CSAW CTF 2015
**Difficulty:** 

## Description

by polym We are given a pcap that we open with wireshark: We see a bunch of TCP, TLSv1.2, HTTP and SSL packets: Searching for the string flag, we see something interesting: Let's find that string using wireshark: Looks like some sort of python script was transferred. We can extract that python script using the TCP follow feature of wireshark. Analyze -> Follow -> TCP Stream: Save it as transfer.py, fix some intendation issues and comment out the base64 encoded rest of the TCP stream conversation. The last steps are writing a decode function (look at some other writeups) to receive the flag: <REDACTED_FLAG>.

## Concept

by polym We are given a pcap that we open with wireshark: We see a bunch of TCP, TLSv1.2, HTTP and SSL packets: Searching for the string flag, we see something interesting: Let's find that string using wireshark: Looks like some sort of python script was transferred. We can extract that python script using the TCP follow feature of wireshark. Analyze -> Follow -> TCP Stream: Save it as transfer.py, fix some intendation issues and comment out the base64 encoded rest of the TCP stream conversation. The last steps are writing a decode function (look at some other writeups) to receive the flag: <REDACTED_FLAG>.

## Objective

Reproduce the documented solution for CSAW QUALS 2015: transfer-100 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up
- Write-up (command 2)

## Tools

python, strings, wireshark, tshark

## Phases

### analysis: Write-up

by polym We are given a pcap that we open with wireshark: We see a bunch of TCP, TLSv1.2, HTTP and SSL packets: Searching for the string flag, we see something interesting: Let's find that string using wireshark: Looks like some sort of python script was transferred. We can extract that python script using the TCP follow feature of wireshark. Analyze -> Follow -> TCP Stream: Save it as transfer.py, fix some intendation issues and comment out the base64 encoded rest of the TCP stream conversation

```bash
tshark -r net_756d631588cb0a400cc16d1848a5f0fb.pcap  | awk '{print $7}' | sort | uniq -c | sort -n
  56 SSL
  89 HTTP
 508 TLSv1.2
1585 TCP
```

**Expected:** We see a bunch of TCP, TLSv1.

### analysis: Write-up (command 2)

by polym We are given a pcap that we open with wireshark: We see a bunch of TCP, TLSv1.2, HTTP and SSL packets: Searching for the string flag, we see something interesting: Let's find that string using wireshark: Looks like some sort of python script was transferred. We can extract that python script using the TCP follow feature of wireshark. Analyze -> Follow -> TCP Stream: Save it as transfer.py, fix some intendation issues and comment out the base64 encoded rest of the TCP stream conversation

```bash
strings net_756d631588cb0a400cc16d1848a5f0fb.pcap | grep -i flag
FLAG = '<REDACTED_FLAG>'
print encode(FLAG, cnt=?)o
```

**Expected:** We see a bunch of TCP, TLSv1.

## Source

- Repository: `ctfs/write-ups-2015`
- Path: `csaw-ctf-2015/forensics/transfer-100/README.md`
- Commit: `172d7cf5cfc238804e127e299868365bec1c19ee`
- URL: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/csaw-ctf-2015/forensics/transfer-100/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
