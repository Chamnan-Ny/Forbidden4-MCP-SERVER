# Packets Primer

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-D8FBD74B962DB426`
> Repository: Cajac/picoCTF-Writeups
> Original path: picoCTF_2022/Forensics/Packets_Primer.md
> Source: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoCTF_2022/Forensics/Packets_Primer.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `network_forensics`
**Platform:** picoCTF
**Difficulty:** medium

## Description

Challenge link: https://learn.cylabacademy.org/library/286

## Concept

Challenge link: https://learn.cylabacademy.org/library/286

## Objective

Reproduce the documented solution for Packets Primer and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Challenge information
- Commandline Solution
- Commandline Solution (command 2)
- Commandline Solution (command 3)

## Tools

file, wireshark, tshark

## Phases

### analysis: Challenge information

Challenge link: https://learn.cylabacademy.org/library/286

**Expected:** Level: Medium
Points: 100
Tags: picoCTF 2022, Forensics, pcap
Meta Tags: Walkthrough, Walk-through, Write-up, Writeup
Author: LT 'SYREAL' JONES

Description:
Download the packet capture file and use packet analysis software to find the flag.

Hints:
1. Wireshark, if you can install and use it, is probably the most beginner friendly packet analysis software product.

### exploitation: Commandline Solution

Wireshark also has a commandline version called tshark. Without any parameters other than the PCAP-file to analyse the output resembles the GUI output We set display filters with the -Y parameter To output only specific fields we add -T fields and then add one or more fields with the -e parameter The output here is in hex, but we can convert it with xxd Finally, we can remove the spaces with tr -d For additional information, please see the references below.

```bash
┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2022/Forensics/Packets_Primer]
└─$ tshark -r network-dump.flag.pcap
    1 2021-09-24 19:26:35.244594    {target_ip} → {target_ip}     TCP 74 48750 → 9000 [SYN] Seq=0 Win=64240 Len=0 MSS=1460 SACK_PERM TSval=2379213156 TSecr=0 WS=128
    2 2021-09-24 19:26:35.245490     {target_ip} → {target_ip}    TCP 74 9000 → 48750 [SYN, ACK] Seq=0 Ack=1 Win=65160 Len=0 MSS=1460 SACK_PERM TSval=1760620995 TSecr=2379213156 WS=128
    3 2021-09-24 19:26:35.245600    {target_ip} → {target_ip}     TCP 66 48750 → 9000 [ACK] Seq=1 Ack=1 Win=64256 Len=0 TSval=2379213157 TSecr=1760620995
    4 2021-09-24 19:26:35.245819    {target_ip} → {target_ip}     TCP 126 48750 → 9000 [PSH, ACK] Seq=1 Ack=1 Win=64256 Len=60 TSval=2379213157 TSecr=1760620995
    5 2021-09-24 19:26:35.246625     {target_ip} → {target_ip}    TCP 66 9000 → 48750 [ACK] Seq=1 Ack=61 Win=65152 Len=0 TSval=1760620996 TSecr=2379213157
    6 2021-09-24 19:26:40.265000 PCSSystemtec_93:ce:73 → PCSSystemtec_af:39:9f ARP 60 Who has {target_ip}? Tell {target_ip}
    7 2021-09-24 19:26:40.265048 PCSSystemtec_af:39:9f → PCSSystemtec_93:ce:73 ARP 42 {target_ip} is at 08:00:27:af:39:9f
    8 2021-09-24 19:26:40.276530 PCSSystemtec_af:39:9f → PCSSystemtec_93:ce:73 ARP 42 Who has {target_ip}? Tell {target_ip}
    9 2021-09-24 19:26:40.277416 PCSSystemtec_93:ce:73 → PCSSystemtec_af:39:9f ARP 60 {target_ip} is at 08:00:27:93:ce:73
```

**Expected:** ┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2022/Forensics/Packets_Primer]
└─$ tshark -r network-dump.flag.pcap -Y 'tcp.payload contains "p i c o C T F"' -T fields -e tcp.payload
7020692063206f204320542046207b207020342063206b20332037205f2035206820342072206b205f20622039206420352033203720362035207d0a

### exploitation: Commandline Solution (command 2)

Wireshark also has a commandline version called tshark. Without any parameters other than the PCAP-file to analyse the output resembles the GUI output We set display filters with the -Y parameter To output only specific fields we add -T fields and then add one or more fields with the -e parameter The output here is in hex, but we can convert it with xxd Finally, we can remove the spaces with tr -d For additional information, please see the references below.

```bash
┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2022/Forensics/Packets_Primer]
└─$ tshark -r network-dump.flag.pcap -Y 'tcp.payload contains "p i c o C T F"'
    4 2021-09-24 19:26:35.245819    {target_ip} → {target_ip}     TCP 126 48750 → 9000 [PSH, ACK] Seq=1 Ack=1 Win=64256 Len=60 TSval=2379213157 TSecr=1760620995
```

**Expected:** ┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2022/Forensics/Packets_Primer]
└─$ tshark -r network-dump.flag.pcap -Y 'tcp.payload contains "p i c o C T F"' -T fields -e tcp.payload
7020692063206f204320542046207b207020342063206b20332037205f2035206820342072206b205f20622039206420352033203720362035207d0a

### exploitation: Commandline Solution (command 3)

Wireshark also has a commandline version called tshark. Without any parameters other than the PCAP-file to analyse the output resembles the GUI output We set display filters with the -Y parameter To output only specific fields we add -T fields and then add one or more fields with the -e parameter The output here is in hex, but we can convert it with xxd Finally, we can remove the spaces with tr -d For additional information, please see the references below.

```bash
┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2022/Forensics/Packets_Primer]
└─$ tshark -r network-dump.flag.pcap -Y 'tcp.payload contains "p i c o C T F"' -T fields -e tcp.payload | xxd -r -p
p i c o C T F { p  5 }
```

**Expected:** ┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2022/Forensics/Packets_Primer]
└─$ tshark -r network-dump.flag.pcap -Y 'tcp.payload contains "p i c o C T F"' -T fields -e tcp.payload
7020692063206f204320542046207b207020342063206b20332037205f2035206820342072206b205f20622039206420352033203720362035207d0a

## Source

- Repository: `Cajac/picoCTF-Writeups`
- Path: `picoCTF_2022/Forensics/Packets_Primer.md`
- Commit: `294db2d7d9e1280a11735a2e0d68c72338fec598`
- URL: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoCTF_2022/Forensics/Packets_Primer.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
