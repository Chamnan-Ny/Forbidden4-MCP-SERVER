# Ghost in the Shellcode 2015: Cloudfs

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-853B12E1D004BE0D`
> Repository: ctfs/write-ups-2015
> Original path: ghost-in-the-shellcode-2015/forensics/cloudfs/README.md
> Source: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/ghost-in-the-shellcode-2015/forensics/cloudfs/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `network_forensics`
**Platform:** Ghost In The Shellcode 2015
**Difficulty:** 

## Description

by boogy The file we were given if a pcapng file. To be able to read'it with scapy we need to convert it to pcap. The easiest way is to use tcpdump as so: Use scapy to extract all icmp packets:

## Concept

by boogy The file we were given if a pcapng file. To be able to read'it with scapy we need to convert it to pcap. The easiest way is to use tcpdump as so: Use scapy to extract all icmp packets:

## Objective

Reproduce the documented solution for Ghost in the Shellcode 2015: Cloudfs and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up
- Write-up (command 2)
- Write-up (command 3)

## Tools

python, file, binwalk, tcpdump

## Phases

### analysis: Write-up

by boogy The file we were given if a pcapng file. To be able to read'it with scapy we need to convert it to pcap. The easiest way is to use tcpdump as so: Use scapy to extract all icmp packets:

```bash
tcpdump -r cloudfs-31c938df3531611b82fddf0685784a2b67373305ec689015f193a555b756beb2 -w cloudfs.pcap
```

### analysis: Write-up (command 2)

by boogy The file we were given if a pcapng file. To be able to read'it with scapy we need to convert it to pcap. The easiest way is to use tcpdump as so: Use scapy to extract all icmp packets:

```python
#!/usr/bin/env python
# -\*- coding: utf-8 -\*-
from scapy.all import *

r = rdpcap("cloudfs.pcap")
l = len(r)
print l
D = []
for i in range(0, l):
    if ICMP in r[i]:
        print 'OK'
        print r[i][ICMP].summary()
        if r[i][ICMP].type == 8 : # ICMP request
            d = str(r[i][Raw]).encode('hex')
            if d not in D:
                D.append(d)
f = open('flag.bin', 'w')
f.write(''.join(D))
f.close()
```

### analysis: Write-up (command 3)

by boogy The file we were given if a pcapng file. To be able to read'it with scapy we need to convert it to pcap. The easiest way is to use tcpdump as so: Use scapy to extract all icmp packets:

```bash
binwalk flag
DECIMAL           HEX               DESCRIPTION
-------------------------------------------------------------------------------------------------------
1480              0x5C8             bzip2 compressed data, block size = 900k
```

## Source

- Repository: `ctfs/write-ups-2015`
- Path: `ghost-in-the-shellcode-2015/forensics/cloudfs/README.md`
- Commit: `172d7cf5cfc238804e127e299868365bec1c19ee`
- URL: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/ghost-in-the-shellcode-2015/forensics/cloudfs/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
