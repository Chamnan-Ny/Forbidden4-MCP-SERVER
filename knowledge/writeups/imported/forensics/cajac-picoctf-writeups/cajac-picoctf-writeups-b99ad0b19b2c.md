# shark on wire 2

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-6F3DF8BF5C0843C8`
> Repository: Cajac/picoCTF-Writeups
> Original path: picoCTF_2019/Forensics/shark_on_wire_2.md
> Source: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoCTF_2019/Forensics/shark_on_wire_2.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `network_forensics`
**Platform:** picoCTF
**Difficulty:** medium

## Description

Challenge link: https://learn.cylabacademy.org/library/84

## Concept

Challenge link: https://learn.cylabacademy.org/library/84

## Objective

Reproduce the documented solution for shark on wire 2 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Challenge information
- Solution
- Solution (command 2)
- Solution (command 3)

## Tools

python, file, wireshark, tshark

## Phases

### analysis: Challenge information

Challenge link: https://learn.cylabacademy.org/library/84

**Expected:** Level: Medium
Tags: picoCTF 2019, Forensics
Meta Tags: Walkthrough, Walk-through, Write-up, Writeup
Author: DANNY
 
Description:
We found this packet capture. Recover the flag that was pilfered from the network.

Hints:
(None)

### exploitation: Solution

Open up the PCAP-file in Wireshark. Let's start following the UDP streams and look for the flag as in the previous challenge. A number of streams contains what could be partial flag data, for example these: But I never made any sense of these. Also, UDP Stream #32 contains the text start. And after that a number of streams (e.g. stream #33 - #52) contains what seems to be a random number of as. Finally, UDP Stream #60 contains the text end. These connections are all between source {target_ip} and

```bash
┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2019/Forensics/Shark_on_wire_2]
└─$ tshark -nr capture.pcap  -Y 'udp.dstport == 22'
 1104 991.587437    {target_ip} → {target_ip}     UDP 60 5000 → 22 Len=5
 1106 993.672341    {target_ip} → {target_ip}     UDP 60 5112 → 22 Len=5
 1118 1006.227400    {target_ip} → {target_ip}     UDP 60 5105 → 22 Len=5
 1122 1008.323546    {target_ip} → {target_ip}     UDP 60 5099 → 22 Len=5
 1124 1010.428768    {target_ip} → {target_ip}     UDP 60 5111 → 22 Len=5
 1129 1012.535515    {target_ip} → {target_ip}     UDP 60 5067 → 22 Len=5
 1131 1014.627130    {target_ip} → {target_ip}     UDP 60 5084 → 22 Len=5
 1133 1016.719657    {target_ip} → {target_ip}     UDP 60 5070 → 22 Len=5
 1135 1018.807279    {target_ip} → {target_ip}     UDP 60 5123 → 22 Len=5
 1137 1020.899193    {target_ip} → {target_ip}     UDP 60 5112 → 22 Len=5
 1139 1022.991480    {target_ip} → {target_ip}     UDP 60 5049 → 22 Len=5
 1141 1025.083748    {target_ip} → {target_ip}     UDP 60 5076 → 22 Len=5
 1143 1027.167730    {target_ip} → {target_ip}     UDP 60 5076 → 22 Len=5
 1145 1029.255106    {target_ip} → {target_ip}     UDP 60 5102 → 22 Len=5
 1147 1031.334799    {target_ip} → {target_ip}     UDP 60 5051 → 22 Len=5
 1162 1043.850969    {target_ip} → {target_ip}     UDP 60 5114 → 22 Len=5
 1164 1045.934960    {target_ip} → {target_ip}     UDP 60 5051 → 22 Len=5
 1166 1048.019181    {target_ip} → {target_ip}     UDP 60 5100 → 22 Len=5
 1172 1054.255069    {target_ip} → {target_ip}     UDP 60 5095 → 22 Len=5
 1178 1060.507360    {target_ip} → {target_ip}     UDP 60 5100 → 22 Len=5
 1180 1062.619741    {target_ip} → {target_ip}     UDP 60 5097 → 22 Len=5
 1187 1066.779955    {target_ip} → {target_ip}     UDP 60 5116 → 22 Len=5
 1189 1068.867478    {target_ip} → {target_ip}     UDP 60 5097 → 22 Len=5
 1192 1070.959143    {target_ip} → {target_ip}     UDP 60 5095 → 22 Len=5
 1196 1073.043525    {target_ip} → {target_ip}     UDP 60 5118 → 22 Len=5
 1199 1075.127069    {target_ip} → {target_ip}     UDP 60 5049 → 22 Len=5
 1267 1139.786992    {target_ip} → {target_ip}     UDP 60 5097 → 22 Len=5
 1272 1141.870974    {target_ip} → {target_ip}     UDP 60 5095 → 22 Len=5
 1274 1143.955404    {target_ip} → {target_ip}     UDP 60 5115 → 22 Len=5
 1276 1146.043247    {target_ip} → {target_ip}     UDP 60 5116 → 22 Len=5
 1284 1154.383039    {target_ip} → {target_ip}     UDP 60 5051 → 22 Len=5
 1286 1156.475039    {target_ip} → {target_ip}     UDP 60 5103 → 22 Len=5
 1296 1166.882937    {target_ip} → {target_ip}     UDP 60 5048 → 22 Len=5
 1301 1168.975486    {target_ip} → {target_ip}     UDP 60 5125 → 22 Len=5
 1303 1171.059146    {target_ip} → {target_ip}     UDP 60 5000 → 22 Len=3
```

### exploitation: Solution (command 2)

Open up the PCAP-file in Wireshark. Let's start following the UDP streams and look for the flag as in the previous challenge. A number of streams contains what could be partial flag data, for example these: But I never made any sense of these. Also, UDP Stream #32 contains the text start. And after that a number of streams (e.g. stream #33 - #52) contains what seems to be a random number of as. Finally, UDP Stream #60 contains the text end. These connections are all between source {target_ip} and

```python
#!/usr/bin/python

from scapy.all import *

packets = rdpcap('capture.pcap')

flag = ''
for packet in packets:
    if UDP in packet and packet[UDP].dport == 22:
        flag += chr(packet[UDP].sport - 5000)
        
print(flag)
```

### exploitation: Solution (command 3)

Open up the PCAP-file in Wireshark. Let's start following the UDP streams and look for the flag as in the previous challenge. A number of streams contains what could be partial flag data, for example these: But I never made any sense of these. Also, UDP Stream #32 contains the text start. And after that a number of streams (e.g. stream #33 - #52) contains what seems to be a random number of as. Finally, UDP Stream #60 contains the text end. These connections are all between source {target_ip} and

```bash
┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2019/Forensics/Shark_on_wire_2]
└─$ ./decode.py
<REDACTED_FLAG>
```

## Source

- Repository: `Cajac/picoCTF-Writeups`
- Path: `picoCTF_2019/Forensics/shark_on_wire_2.md`
- Commit: `294db2d7d9e1280a11735a2e0d68c72338fec598`
- URL: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoCTF_2019/Forensics/shark_on_wire_2.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
