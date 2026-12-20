# Wireshark doo dooo do doo...

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-40E9681087A3A9FC`
> Repository: Cajac/picoCTF-Writeups
> Original path: picoCTF_2021/Forensics/Wireshark_doo_dooo_do_doo.md
> Source: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoCTF_2021/Forensics/Wireshark_doo_dooo_do_doo.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `network_forensics`
**Platform:** picoCTF
**Difficulty:** medium

## Description

Challenge link: https://learn.cylabacademy.org/library/115

## Concept

Challenge link: https://learn.cylabacademy.org/library/115

## Objective

Reproduce the documented solution for Wireshark doo dooo do doo... and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Challenge information
- Solution
- Decode the flag with a rot13 tool
- Decode the flag with the tr command

## Tools

file, wireshark, cyberchef

## Phases

### analysis: Challenge information

Challenge link: https://learn.cylabacademy.org/library/115

**Expected:** Level: Medium
Points: 50
Tags: picoCTF 2021, Forensics
Meta Tags: Walkthrough, Walk-through, Write-up, Writeup
Author: DYLAN

Description:
Can you find the flag? 
shark1.pcapng.
 
Hints:
(None)

### exploitation: Solution

Open up the PCAP-file in Wireshark. On easier challenges it can sometimes be worth searching for the flag in plaintext by entering a display filter of tcp.payload contains "picoCTF". However, in this case it doesn't work. No packets matches. Let's get an overview of the traffic by selecting Protocol Hierarchy from the Statistics menu. The traffic consists almost exclusively of HTTP-traffic. Set a display filter of http. Then right-click on the first displayed packet (packet #2) and select Follow

**Expected:** GET / HTTP/1.1
Host: {target_ip}
Connection: keep-alive
Cache-Control: max-age=0
Upgrade-Insecure-Requests: 1
User-Agent: Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/84.0.4147.105 Safari/537.36
Accept: text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.9
Accept-Encoding: gzip, deflate
Accept-Language: en-US,en;q=0.9

HTTP/1.1 200 OK
Date: Mon, 10 Aug 2020 01:51:45 GMT
Server: Apache/2.4.29 (Ubuntu)
Last-Modified: Fri, 07 Aug 2020 00:45:02 GMT
ETag: "2f-5ac3eea4fcf01"
Accept-Ranges: bytes
Content-Length: 47
Keep-Alive: timeout=5, max=100
Connection: Keep-Alive
Content-Type: text/html

Gur synt vf <REDACTED_FLAG>

### flag_recovery: Decode the flag with a rot13 tool

Alternatively, we can use a prepackaged rot13 tool. There are at least two sets of packages that contains prepacked rot13 tools: hxtools bsdgames Install them with either sudo apt install hxtools or sudo apt install bsdgames. The tool from hxtools installs as /usr/bin/rot13 and is a script that invokes the tr command more or less as described below. The tool from bsdgames installs as /usr/games/rot13 and calls the caesar tool (which is also included in the package) but with a rotation of 13. Aft

```bash
┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2021/Forensics/Wireshark_doo_dooo_do_doo]
└─$ echo "Gur synt vf <REDACTED_FLAG>" | rot13
The flag is <REDACTED_FLAG>
```

### flag_recovery: Decode the flag with the tr command

Finally, we can use the tr tool to do the decoding For additional information, please see the references below.

```bash
┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2021/Forensics/Wireshark_doo_dooo_do_doo]
└─$ echo "Gur synt vf <REDACTED_FLAG>" | tr 'A-Za-z' 'N-ZA-Mn-za-m'
The flag is <REDACTED_FLAG>
```

## Source

- Repository: `Cajac/picoCTF-Writeups`
- Path: `picoCTF_2021/Forensics/Wireshark_doo_dooo_do_doo.md`
- Commit: `294db2d7d9e1280a11735a2e0d68c72338fec598`
- URL: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoCTF_2021/Forensics/Wireshark_doo_dooo_do_doo.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
