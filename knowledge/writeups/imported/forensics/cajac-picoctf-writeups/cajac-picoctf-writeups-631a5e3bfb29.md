# FindAndOpen

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-53F19CE4DB4B09F8`
> Repository: Cajac/picoCTF-Writeups
> Original path: picoCTF_2023/Forensics/FindAndOpen.md
> Source: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoCTF_2023/Forensics/FindAndOpen.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `network_forensics`
**Platform:** picoCTF
**Difficulty:** medium

## Description

Challenge link: https://learn.cylabacademy.org/library/348

## Concept

Challenge link: https://learn.cylabacademy.org/library/348

## Objective

Reproduce the documented solution for FindAndOpen and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Challenge information
- Decode the data
- Get the flag

## Tools

file, wireshark, tshark

## Phases

### analysis: Challenge information

Challenge link: https://learn.cylabacademy.org/library/348

**Expected:** Level: Medium
Points: 200
Tags: picoCTF 2023, Forensics
Meta Tags: Walkthrough, Walk-through, Write-up, Writeup
Author: MUBARAK MIKAIL

Description:
Someone might have hidden the password in the trace file.
Find the key to unlock this file. This tracefile might be good to analyze.

Hints:
1. Download the pcap and look for the password or flag.
2. Don't try to use a password cracking tool, there are easier ways here.

### exploitation: Decode the data

Let's use tshark to extract only the data.data field from these two communications. Then we make it unique with uniq, convert the data to ascii with xxd and then base64 decode OK, looks like we have a possible password/secret for the zip-file (<REDACTED_FLAG>

```bash
┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2023/Forensics/FindAndOpen]
└─$ tshark -r dump.pcap -Y 'eth.type == 0x4c4b' -T fields -e data.data | uniq | xxd -r -p | base64 -d
This is the secret: <REDACTED_SECRET>

┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2023/Forensics/FindAndOpen]
└─$ tshark -r dump.pcap -Y 'eth.type == 0x7361' -T fields -e data.data | uniq | xxd -r -p | base64 -d
"��base64: invalid input
```

### flag_recovery: Get the flag

Finally, we unpack the zip-file and get the flag For additional information, please see the references below.

**Expected:** ┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2023/Forensics/FindAndOpen]
└─$ unzip flag.zip 
Archive:  flag.zip
[flag.zip] flag password: 
 <REDACTED_SECRET> flag                    

┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2023/Forensics/FindAndOpen]
└─$ cat flag                   
<REDACTED_FLAG>

## Source

- Repository: `Cajac/picoCTF-Writeups`
- Path: `picoCTF_2023/Forensics/FindAndOpen.md`
- Commit: `294db2d7d9e1280a11735a2e0d68c72338fec598`
- URL: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoCTF_2023/Forensics/FindAndOpen.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
