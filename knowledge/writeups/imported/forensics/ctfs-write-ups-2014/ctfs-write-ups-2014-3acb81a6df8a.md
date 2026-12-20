# ASIS Cyber Security Contest Quals 2014: forensic

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-752AACCCC5C46855`
> Repository: ctfs/write-ups-2014
> Original path: asis-ctf-quals-2014/forensic/README.md
> Source: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/asis-ctf-quals-2014/forensic/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `network_forensics`
**Platform:** Asis CTF Quals 2014
**Difficulty:** 

## Description

Let’s see what the provided file could be: So, we extract the file using the built-in xz or unxz commands: xz -dc forensic_150 unxz forensic_150 Alternatively, extract the provided file using p7zip: Let’s find out what the extracted file is: Extract the tar archive: And inspect the extracted file: This is a pcap file. Let’s open it in Wireshark and fire up a packet search for the string “flag” in the packet bytes. All results seem to be comments to some HTML/JavaScript code about a boolean variable (a flag) — except for one result, which seems to be the result of a file download called myfile. Extracting this file from the pcap and using the Linux file command we see that myfile is actually

## Concept

Let’s see what the provided file could be: So, we extract the file using the built-in xz or unxz commands: xz -dc forensic_150 unxz forensic_150 Alternatively, extract the provided file using p7zip: Let’s find out what the extracted file is: Extract the tar archive: And inspect the extracted file: This is a pcap file. Let’s open it in Wireshark and fire up a packet search for the string “flag” in the packet bytes. All results seem to be comments to some HTML/JavaScript code about a boolean variable (a flag) — except for one result, which seems to be the result of a file download called myfile. Extracting this file from the pcap and using the Linux file command we see that myfile is actually

## Objective

Reproduce the documented solution for ASIS Cyber Security Contest Quals 2014: forensic and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up
- Write-up (command 2)
- Write-up (command 3)

## Tools

file, wireshark, tcpdump

## Phases

### analysis: Write-up

Let’s see what the provided file could be: So, we extract the file using the built-in xz or unxz commands: xz -dc forensic_150 unxz forensic_150 Alternatively, extract the provided file using p7zip: Let’s find out what the extracted file is: Extract the tar archive: And inspect the extracted file: This is a pcap file. Let’s open it in Wireshark and fire up a packet search for the string “flag” in the packet bytes. All results seem to be comments to some HTML/JavaScript code about a boolean varia

```bash
file forensic_150_d0a3ca9740270f3b30e56c9cfa3050f3
forensic_150_d0a3ca9740270f3b30e56c9cfa3050f3: xz compressed data
```

**Expected:** we see that myfile is actually another pcap file.

### analysis: Write-up (command 2)

Let’s see what the provided file could be: So, we extract the file using the built-in xz or unxz commands: xz -dc forensic_150 unxz forensic_150 Alternatively, extract the provided file using p7zip: Let’s find out what the extracted file is: Extract the tar archive: And inspect the extracted file: This is a pcap file. Let’s open it in Wireshark and fire up a packet search for the string “flag” in the packet bytes. All results seem to be comments to some HTML/JavaScript code about a boolean varia

```bash
7z x forensic_150_d0a3ca9740270f3b30e56c9cfa3050f3
```

**Expected:** we see that myfile is actually another pcap file.

### analysis: Write-up (command 3)

Let’s see what the provided file could be: So, we extract the file using the built-in xz or unxz commands: xz -dc forensic_150 unxz forensic_150 Alternatively, extract the provided file using p7zip: Let’s find out what the extracted file is: Extract the tar archive: And inspect the extracted file: This is a pcap file. Let’s open it in Wireshark and fire up a packet search for the string “flag” in the packet bytes. All results seem to be comments to some HTML/JavaScript code about a boolean varia

```bash
file forensic_150
forensic_150: POSIX tar archive
```

**Expected:** we see that myfile is actually another pcap file.

## Source

- Repository: `ctfs/write-ups-2014`
- Path: `asis-ctf-quals-2014/forensic/README.md`
- Commit: `b02bcbb2737907dd0aa39c5d4df1d1e270958f54`
- URL: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/asis-ctf-quals-2014/forensic/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
