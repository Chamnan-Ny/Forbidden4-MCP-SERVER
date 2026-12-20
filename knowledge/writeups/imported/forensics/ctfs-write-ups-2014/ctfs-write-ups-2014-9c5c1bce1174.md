# CSAW CTF 2014: why not sftp?

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-503EB36E3016FBE5`
> Repository: ctfs/write-ups-2014
> Original path: csaw-ctf-2014/why-not-sftp/README.md
> Source: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/csaw-ctf-2014/why-not-sftp/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `network_forensics`
**Platform:** CSAW CTF 2014
**Difficulty:** 

## Description

Open the provided traffic-5.pcap file in Wireshark. There are various ways to look for interesting packets: 1. Go to _Statistics_ → _Conversations_ and look for interesting traffic patterns. Or, alternatively… 2. Go to _Edit_ → _Find Packet_ → _String_ → _Search in packet bytes_, and enter flag. Or, alternatively… 3. The challenge name hints at FTP usage, so let’s filter the packet captures over the FTP-DATA protocol by typing ftp-data into the filter box. Click the capture labeled number 413. Right-click the capture and select _Follow TCP Stream_. Notice how the first few bytes match the file header for ZIP files (PK\x03\x04). To extract this ZIP file from the PCAP file, click the Save As b

## Concept

Open the provided traffic-5.pcap file in Wireshark. There are various ways to look for interesting packets: 1. Go to _Statistics_ → _Conversations_ and look for interesting traffic patterns. Or, alternatively… 2. Go to _Edit_ → _Find Packet_ → _String_ → _Search in packet bytes_, and enter flag. Or, alternatively… 3. The challenge name hints at FTP usage, so let’s filter the packet captures over the FTP-DATA protocol by typing ftp-data into the filter box. Click the capture labeled number 413. Right-click the capture and select _Follow TCP Stream_. Notice how the first few bytes match the file header for ZIP files (PK\x03\x04). To extract this ZIP file from the PCAP file, click the Save As b

## Objective

Reproduce the documented solution for CSAW CTF 2014: why not sftp? and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up

## Tools

file, wireshark

## Phases

### analysis: Write-up

Open the provided traffic-5.pcap file in Wireshark. There are various ways to look for interesting packets: 1. Go to _Statistics_ → _Conversations_ and look for interesting traffic patterns. Or, alternatively… 2. Go to _Edit_ → _Find Packet_ → _String_ → _Search in packet bytes_, and enter flag. Or, alternatively… 3. The challenge name hints at FTP usage, so let’s filter the packet captures over the FTP-DATA protocol by typing ftp-data into the filter box. Click the capture labeled number 413. R

Documented artifact:
<REDACTED_FLAG>

## Source

- Repository: `ctfs/write-ups-2014`
- Path: `csaw-ctf-2014/why-not-sftp/README.md`
- Commit: `b02bcbb2737907dd0aa39c5d4df1d1e270958f54`
- URL: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/csaw-ctf-2014/why-not-sftp/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
