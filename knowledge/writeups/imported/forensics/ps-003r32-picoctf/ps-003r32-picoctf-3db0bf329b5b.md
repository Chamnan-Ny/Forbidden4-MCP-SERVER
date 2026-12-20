# PcapPoisoning

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-8212DB1F74C1C796`
> Repository: PS-003R32/picoCTF
> Original path: picoCTF-2023/Forensics/PcapPoisoning.md
> Source: https://github.com/PS-003R32/picoCTF/blob/bcaf80b370d938d63f2b924f648d681ce5fd96da/picoCTF-2023/Forensics/PcapPoisoning.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `network_forensics`
**Platform:** picoCTF
**Difficulty:** 

## Description

How about some hide and seek heh? Download this file and find the flag. In this challenge we have to analyze the trace.pcap file. Download the file and open it using wireshark wireshark trace.pcap. You will notice it has over 1500 packets, which will be hard for us to find the flaf. We will use the find packet utility in wireshark. press Ctrl+F to open the window. And we have found our flag but its encrypted. You can manually type in the flag by right click and follow TCP stream or Right click on the picoCTf string and copy it as a base64 string so that it will be easy for us to decode it using the base64 cli utility. Now open a terminal window and use the following command to decode the base64 string: Flag:

## Concept

How about some hide and seek heh? Download this file and find the flag. In this challenge we have to analyze the trace.pcap file. Download the file and open it using wireshark wireshark trace.pcap. You will notice it has over 1500 packets, which will be hard for us to find the flaf. We will use the find packet utility in wireshark. press Ctrl+F to open the window. And we have found our flag but its encrypted. You can manually type in the flag by right click and follow TCP stream or Right click on the picoCTf string and copy it as a base64 string so that it will be easy for us to decode it using the base64 cli utility. Now open a terminal window and use the following command to decode the base64 string: Flag:

## Objective

Reproduce the documented solution for PcapPoisoning and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2

## Tools

file, wireshark

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```bash
echo "" | base64 -d
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

**Expected:** <REDACTED_FLAG>

## Source

- Repository: `PS-003R32/picoCTF`
- Path: `picoCTF-2023/Forensics/PcapPoisoning.md`
- Commit: `bcaf80b370d938d63f2b924f648d681ce5fd96da`
- URL: https://github.com/PS-003R32/picoCTF/blob/bcaf80b370d938d63f2b924f648d681ce5fd96da/picoCTF-2023/Forensics/PcapPoisoning.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
