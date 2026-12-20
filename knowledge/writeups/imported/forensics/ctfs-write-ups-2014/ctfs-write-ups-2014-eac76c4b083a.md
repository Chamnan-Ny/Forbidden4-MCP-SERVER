# CSAW CTF 2014: Big Data

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-9CF3103D214DB97E`
> Repository: ctfs/write-ups-2014
> Original path: csaw-ctf-2014/big-data/README.md
> Source: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/csaw-ctf-2014/big-data/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `network_forensics`
**Platform:** CSAW CTF 2014
**Difficulty:** 

## Description

Open the provided pcap.pcapng file in Wireshark. Go to _Edit_ → _Find Packet_ → _String_ → _Search in packet bytes_, and enter password. This reveals an exchange over the telnet protocol where a server asks for a password. The next packets each contain a single character of the password, sent from the client to the server. To quickly view them all, right-click on the first packet and click _Follow TCP Stream_. This reveals the following: The flag is bigdataisaproblemnotasolution.

## Concept

Open the provided pcap.pcapng file in Wireshark. Go to _Edit_ → _Find Packet_ → _String_ → _Search in packet bytes_, and enter password. This reveals an exchange over the telnet protocol where a server asks for a password. The next packets each contain a single character of the password, sent from the client to the server. To quickly view them all, right-click on the first packet and click _Follow TCP Stream_. This reveals the following: The flag is bigdataisaproblemnotasolution.

## Objective

Reproduce the documented solution for CSAW CTF 2014: Big Data and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up

## Tools

file, wireshark

## Phases

### analysis: Write-up

Open the provided pcap.pcapng file in Wireshark. Go to _Edit_ → _Find Packet_ → _String_ → _Search in packet bytes_, and enter password. This reveals an exchange over the telnet protocol where a server asks for a password. The next packets each contain a single character of the password, sent from the client to the server. To quickly view them all, right-click on the first packet and click _Follow TCP Stream_. This reveals the following: The flag is bigdataisaproblemnotasolution.

Documented artifact:
Linux 3.13.0-32-generic (ubuntu) (pts/0)

..ubuntu login: j.ju.ul.li.ia.an.n
.
..Password: <REDACTED_SECRET>
.
.
Login incorrect
..ubuntu login:

**Expected:** reveals an exchange over the telnet protocol where a server asks for a password.

## Source

- Repository: `ctfs/write-ups-2014`
- Path: `csaw-ctf-2014/big-data/README.md`
- Commit: `b02bcbb2737907dd0aa39c5d4df1d1e270958f54`
- URL: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/csaw-ctf-2014/big-data/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
