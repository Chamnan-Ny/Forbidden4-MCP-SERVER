# ASIS Cyber Security Contest Quals 2014: Prying ears

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-22FC6662CDC27EB9`
> Repository: ctfs/write-ups-2014
> Original path: asis-ctf-quals-2014/prying-ears/README.md
> Source: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/asis-ctf-quals-2014/prying-ears/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `network_forensics`
**Platform:** Asis CTF Quals 2014
**Difficulty:** 

## Description

Let’s see what the provided file could be: So, we extract the file using the built-in xz or unxz commands: xz -dc forensic_175 unxz forensic_175 Alternatively, extract the provided file using p7zip: Let’s find out what the extracted file is: Extract the tar archive: And inspect the extracted file: The file is a Pcap-ng (Wireshark) file. Running Wireshark’s protocol hierarchy on the file reveals a lot of DNS traffic. We notice that most of this DNS traffic consists of requests to a domain name with the following format: [0-9a-f]{14}.asis.io. However, all of them result in a “not found” response. Looking closer we see that all of the prefixes to .asis.io are hexadecimal digits. The first one i

## Concept

Let’s see what the provided file could be: So, we extract the file using the built-in xz or unxz commands: xz -dc forensic_175 unxz forensic_175 Alternatively, extract the provided file using p7zip: Let’s find out what the extracted file is: Extract the tar archive: And inspect the extracted file: The file is a Pcap-ng (Wireshark) file. Running Wireshark’s protocol hierarchy on the file reveals a lot of DNS traffic. We notice that most of this DNS traffic consists of requests to a domain name with the following format: [0-9a-f]{14}.asis.io. However, all of them result in a “not found” response. Looking closer we see that all of the prefixes to .asis.io are hexadecimal digits. The first one i

## Objective

Reproduce the documented solution for ASIS Cyber Security Contest Quals 2014: Prying ears and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up
- Write-up (command 2)
- Write-up (command 3)

## Tools

file, wireshark

## Phases

### analysis: Write-up

Let’s see what the provided file could be: So, we extract the file using the built-in xz or unxz commands: xz -dc forensic_175 unxz forensic_175 Alternatively, extract the provided file using p7zip: Let’s find out what the extracted file is: Extract the tar archive: And inspect the extracted file: The file is a Pcap-ng (Wireshark) file. Running Wireshark’s protocol hierarchy on the file reveals a lot of DNS traffic. We notice that most of this DNS traffic consists of requests to a domain name wi

```bash
file forensic_175_1f352928fa34c024c9ab15d102b115ce
forensic_175_1f352928fa34c024c9ab15d102b115ce: xz compressed data
```

**Expected:** reveals a lot of DNS traffic.

### analysis: Write-up (command 2)

Let’s see what the provided file could be: So, we extract the file using the built-in xz or unxz commands: xz -dc forensic_175 unxz forensic_175 Alternatively, extract the provided file using p7zip: Let’s find out what the extracted file is: Extract the tar archive: And inspect the extracted file: The file is a Pcap-ng (Wireshark) file. Running Wireshark’s protocol hierarchy on the file reveals a lot of DNS traffic. We notice that most of this DNS traffic consists of requests to a domain name wi

```bash
7z x forensic_175_1f352928fa34c024c9ab15d102b115ce
```

**Expected:** reveals a lot of DNS traffic.

### analysis: Write-up (command 3)

Let’s see what the provided file could be: So, we extract the file using the built-in xz or unxz commands: xz -dc forensic_175 unxz forensic_175 Alternatively, extract the provided file using p7zip: Let’s find out what the extracted file is: Extract the tar archive: And inspect the extracted file: The file is a Pcap-ng (Wireshark) file. Running Wireshark’s protocol hierarchy on the file reveals a lot of DNS traffic. We notice that most of this DNS traffic consists of requests to a domain name wi

```bash
file forensic_175
forensic_175: POSIX tar archive
```

**Expected:** reveals a lot of DNS traffic.

## Source

- Repository: `ctfs/write-ups-2014`
- Path: `asis-ctf-quals-2014/prying-ears/README.md`
- Commit: `b02bcbb2737907dd0aa39c5d4df1d1e270958f54`
- URL: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/asis-ctf-quals-2014/prying-ears/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
