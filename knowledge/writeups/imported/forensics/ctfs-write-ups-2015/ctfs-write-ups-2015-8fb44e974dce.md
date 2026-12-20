# Inc0gnito CTF 2015: leaks-suspected

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-5FFA751D1EBB86D9`
> Repository: ctfs/write-ups-2015
> Original path: inc0gnito-ctf-2015/forensic/leaks-suspected/README.md
> Source: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/inc0gnito-ctf-2015/forensic/leaks-suspected/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `network_forensics`
**Platform:** Inc 0 Gnito CTF 2015
**Difficulty:** 

## Description

by polym We are given a broken pcap, which we can't read with tshark or wireshark. Applying strings on the data blob, we find some ftp transmission messages: Looks like a file named key.zip has been uploaded. Though we cannot read a broken pcap, we can still extract files inside this pcap using foremost: key here is the hexadecimal representation of the final flag, shkiktu.

## Concept

by polym We are given a broken pcap, which we can't read with tshark or wireshark. Applying strings on the data blob, we find some ftp transmission messages: Looks like a file named key.zip has been uploaded. Though we cannot read a broken pcap, we can still extract files inside this pcap using foremost: key here is the hexadecimal representation of the final flag, shkiktu.

## Objective

Reproduce the documented solution for Inc0gnito CTF 2015: leaks-suspected and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up
- Write-up (command 2)

## Tools

strings, file, foremost, wireshark, tshark

## Phases

### analysis: Write-up

by polym We are given a broken pcap, which we can't read with tshark or wireshark. Applying strings on the data blob, we find some ftp transmission messages: Looks like a file named key.zip has been uploaded. Though we cannot read a broken pcap, we can still extract files inside this pcap using foremost: key here is the hexadecimal representation of the final flag, shkiktu.

```bash
strings leakage.pcap
EMd@
PORT 192,168,112,133,201,90
200 Port command successful
6Me@
STOR key.zip
150 Opening data channel for file upload to server of "/key.zip"
,Mf@
keyUT
73686b696b7475
keyUT
(Mh@
(Mi@
226 Successfully transferred "/key.zip"
(Mj@
421 Connection timed out.
(NS@
```

### analysis: Write-up (command 2)

by polym We are given a broken pcap, which we can't read with tshark or wireshark. Applying strings on the data blob, we find some ftp transmission messages: Looks like a file named key.zip has been uploaded. Though we cannot read a broken pcap, we can still extract files inside this pcap using foremost: key here is the hexadecimal representation of the final flag, shkiktu.

```bash
foremost leakage.pcap
Processing: leakage.pcap
|foundat=keyUT
*|
tree output/
output/
├── audit.txt
└── zip
    └── 00000001.zip

1 directory, 2 files
cd output/zip/
7z x 00000001.zip -oout

7-Zip [64] 9.20  Copyright (c) 1999-2010 Igor Pavlov  2010-11-18
p7zip Version 9.20 (locale=utf8,Utf16=on,HugeFiles=on,8 CPUs)

Processing archive: 00000001.zip

Extracting  key

Everything is Ok

Size:       15
Compressed: 64684
cd out
cat key
73686b696b7475
```

## Source

- Repository: `ctfs/write-ups-2015`
- Path: `inc0gnito-ctf-2015/forensic/leaks-suspected/README.md`
- Commit: `172d7cf5cfc238804e127e299868365bec1c19ee`
- URL: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/inc0gnito-ctf-2015/forensic/leaks-suspected/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
