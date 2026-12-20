# MMA-CTF-2015: Splitted

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-4D9129798922B021`
> Repository: ctfs/write-ups-2015
> Original path: mma-ctf-2015/forensics/splitted-30/README.md
> Source: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/mma-ctf-2015/forensics/splitted-30/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `network_forensics`
**Platform:** Mma CTF 2015
**Difficulty:** 

## Description

by polym We are given a 7z zip archive that we first extract using 7z x splitted*.7z -oout. After extraction, we find a tcpdump capture file inside it: We can open it using wireshark to immediately see that a file named flag.zip was transmitted: However, the zip was downloaded partially and in a non-consecutive order: We can extract the parts using wiresharks Extract Objects Feature (unfortunately, I don't know how to do this programmatically - please tell me if you do - whether by scapy, tshark or otherwise): File -> Export Objects -> HTTP -> Save all: Now everything that is left to do is to generate the correct zip in order: We can convert this file, flag.psd, using ImageMagick's convert c

## Concept

by polym We are given a 7z zip archive that we first extract using 7z x splitted*.7z -oout. After extraction, we find a tcpdump capture file inside it: We can open it using wireshark to immediately see that a file named flag.zip was transmitted: However, the zip was downloaded partially and in a non-consecutive order: We can extract the parts using wiresharks Extract Objects Feature (unfortunately, I don't know how to do this programmatically - please tell me if you do - whether by scapy, tshark or otherwise): File -> Export Objects -> HTTP -> Save all: Now everything that is left to do is to generate the correct zip in order: We can convert this file, flag.psd, using ImageMagick's convert c

## Objective

Reproduce the documented solution for MMA-CTF-2015: Splitted and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up
- Write-up (command 2)
- Write-up (command 3)

## Tools

file, wireshark, tshark, tcpdump

## Phases

### analysis: Write-up

by polym We are given a 7z zip archive that we first extract using 7z x splitted*.7z -oout. After extraction, we find a tcpdump capture file inside it: We can open it using wireshark to immediately see that a file named flag.zip was transmitted: However, the zip was downloaded partially and in a non-consecutive order: We can extract the parts using wiresharks Extract Objects Feature (unfortunately, I don't know how to do this programmatically - please tell me if you do - whether by scapy, tshark

```bash
cd splitted
ls
splitted.pcap
file splitted.pcap
splitted.pcap: tcpdump capture file (little-endian) - version 2.4 (Ethernet, capture length 65535)
```

### analysis: Write-up (command 2)

by polym We are given a 7z zip archive that we first extract using 7z x splitted*.7z -oout. After extraction, we find a tcpdump capture file inside it: We can open it using wireshark to immediately see that a file named flag.zip was transmitted: However, the zip was downloaded partially and in a non-consecutive order: We can extract the parts using wiresharks Extract Objects Feature (unfortunately, I don't know how to do this programmatically - please tell me if you do - whether by scapy, tshark

```bash
tshark -r splitted.pcap -V -Y 'http.request' | grep Range
    Range: bytes=2345-2813\r\n
    Range: bytes=0-468\r\n
    Range: bytes=1407-1875\r\n
    Range: bytes=2814-3282\r\n
    Range: bytes=3283-3744\r\n
    Range: bytes=469-937\r\n
    Range: bytes=938-1406\r\n
    Range: bytes=1876-2344\r\n
```

### analysis: Write-up (command 3)

by polym We are given a 7z zip archive that we first extract using 7z x splitted*.7z -oout. After extraction, we find a tcpdump capture file inside it: We can open it using wireshark to immediately see that a file named flag.zip was transmitted: However, the zip was downloaded partially and in a non-consecutive order: We can extract the parts using wiresharks Extract Objects Feature (unfortunately, I don't know how to do this programmatically - please tell me if you do - whether by scapy, tshark

```bash
ls -1
flag(1).zip
flag(2).zip
flag(3).zip
flag(4).zip
flag(5).zip
flag(6).zip
flag(7).zip
flag.zip
splitted.pcap
```

## Source

- Repository: `ctfs/write-ups-2015`
- Path: `mma-ctf-2015/forensics/splitted-30/README.md`
- Commit: `172d7cf5cfc238804e127e299868365bec1c19ee`
- URL: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/mma-ctf-2015/forensics/splitted-30/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
