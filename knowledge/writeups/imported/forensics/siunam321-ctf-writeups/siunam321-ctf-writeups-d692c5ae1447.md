# Attaaaaack 1 - 13

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-09BFC31DB8B0CB17`
> Repository: siunam321/CTF-Writeups
> Original path: CrewCTF-2023/Forensics/Attaaaaack1-13/README.md
> Source: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/CrewCTF-2023/Forensics/Attaaaaack1-13/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `memory_forensics`
**Platform:** CrewCTF 2023
**Difficulty:** 

## Description

161 solves / 100 points Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆

## Concept

161 solves / 100 points Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆

## Objective

Reproduce the documented solution for Attaaaaack 1 - 13 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Find the flag

## Tools

strings, file, volatility

## Phases

### flag_recovery: Find the flag

Armed with Attaaaaack2 - 7's information, we could guess that the runddl.exe is a *keylogger* malware, as we found that it'll retrieve the status of the keyboard (Attaaaaack7). If it's a keylogger, all the key strokes should send to a Command and Control (C2) server and exfiltrate all the key strokes. So, we can try to find all outbound connections and see if it's any weird domains/IP addresses. However, in volatility2, besides plugin netscan (Which is the output of netstat), other listing netwo

**Expected:** ┌[siunam♥Mercury]-(~/ctf/CrewCTF-2023/Forensics/Attaaaaack)-[2023.07.08|22:44:21(HKT)]
└> python2 /opt/volatility/vol.py --profile=Win7SP1x86_23418 -f memdump.raw dumpfiles --dump-dir=runddl -Q 0x000000003ea44038
[...]
┌[siunam♥Mercury]-(~/ctf/CrewCTF-2023/Forensics/Attaaaaack)-[2023.07.08|22:44:41(HKT)]
└> mv runddl/file.None.0x8436b6f0.img runddl/runddl.exe

## Source

- Repository: `siunam321/CTF-Writeups`
- Path: `CrewCTF-2023/Forensics/Attaaaaack1-13/README.md`
- Commit: `da3d58ac75cd60100efc9c824c55750688cd238e`
- URL: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/CrewCTF-2023/Forensics/Attaaaaack1-13/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
