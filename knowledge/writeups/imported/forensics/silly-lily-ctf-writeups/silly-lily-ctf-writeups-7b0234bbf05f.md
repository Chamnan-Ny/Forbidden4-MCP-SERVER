# Brainrot

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-8734B6C7B57CB961`
> Repository: silly-lily/CTF-Writeups
> Original path: 2025_CTF_CIT/Forensics/Brainrot/README.md
> Source: https://github.com/silly-lily/CTF-Writeups/blob/052e8f003ca8db06134b81e7b776fc086280b930/2025_CTF_CIT/Forensics/Brainrot/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `network_forensics`
**Platform:** 2025 CTF CIT
**Difficulty:** 

## Description

Bombardiro Crocodillo or....? You find out... Challenge Files: brainrot.pcap

## Concept

Reproduce the documented solution for Brainrot and recover the flag.

## Objective

Reproduce the documented solution for Brainrot and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 2/2 snippets parsed; none executed.

## Indicators

- Flag
- Flag (command 2)
- Flag (command 3)

## Tools

tshark

## Phases

### flag_recovery: Flag

We can use the tshark tool to extract the payloads of each packet: We need to convert the payloads to ascii since they are in raw hex format: Looking at the ascii payloads, we see one that looks as though it's base64 decoded: Lastly, we base64 decode the payload:

```bash
tshark -r brainrot.pcap -T fields -e data.data
```

### flag_recovery: Flag (command 2)

We can use the tshark tool to extract the payloads of each packet: We need to convert the payloads to ascii since they are in raw hex format: Looking at the ascii payloads, we see one that looks as though it's base64 decoded: Lastly, we base64 decode the payload:

```bash
tshark -r brainrot.pcap -T fields -e data.data | while read line; do echo "$line" | xxd -r -p; echo; done;
```

### flag_recovery: Flag (command 3)

We can use the tshark tool to extract the payloads of each packet: We need to convert the payloads to ascii since they are in raw hex format: Looking at the ascii payloads, we see one that looks as though it's base64 decoded: Lastly, we base64 decode the payload:

Documented artifact:
szEov37nftaktC3
RGCF4YLGu54kOMF0Ag
2n6fD9wUuksNZLy
jYIpuEN3AGExHkPdKwf
5iPOWMp69dAFw8jhPt
9RvpLT5LCl6nj
Shoutout to our sponsors!
z8kAGPw0sjf
aI6qV21LYh1swwo02V
73QvyPeSCIRTt3TGQj
Q0lUe3RyNGw0bDNyMF90cjRsNGw0fQ==
XOsPzqcApbNTYrp
LiJFmt8GOAalbpmL8c
IWIpKUkuxTJ
O1jTgCnRd3Di
e6mub98PwE3wM02j
edwxXaFNRg5q
yUDnuUdtXg3AZo3vX
4utPtrZK1tHCR88qMEcvCdKKD3ExMZ5vuM
GmcGD6zzp8r
QKavufXWafBfeZqRO
vKuU9wlCM6
Xb3xuBj1X7z
BvcrQ6s2LOo
DR6i3vZPFtxAkZQql
8uPCT8UtvOxes
xuxECKirNVfk
ITjkGln10chK
3ok2fcbPqyI2qmGdxf
YBx2o9Ph7eIE38zyf

## Source

- Repository: `silly-lily/CTF-Writeups`
- Path: `2025_CTF_CIT/Forensics/Brainrot/README.md`
- Commit: `052e8f003ca8db06134b81e7b776fc086280b930`
- URL: https://github.com/silly-lily/CTF-Writeups/blob/052e8f003ca8db06134b81e7b776fc086280b930/2025_CTF_CIT/Forensics/Brainrot/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
