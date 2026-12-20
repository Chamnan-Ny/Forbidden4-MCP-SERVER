# shark on wire 1

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-11D5E929050C10B6`
> Repository: Cajac/picoCTF-Writeups
> Original path: picoCTF_2019/Forensics/shark_on_wire_1.md
> Source: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoCTF_2019/Forensics/shark_on_wire_1.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `network_forensics`
**Platform:** picoCTF
**Difficulty:** medium

## Description

Challenge link: https://learn.cylabacademy.org/library/30

## Concept

Challenge link: https://learn.cylabacademy.org/library/30

## Objective

Reproduce the documented solution for shark on wire 1 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Challenge information
- Get Protocol Hierarchy Statistics
- Follow UDP streams
- Follow UDP streams (command 2)

## Tools

file, wireshark, tshark

## Phases

### analysis: Challenge information

Challenge link: https://learn.cylabacademy.org/library/30

**Expected:** Level: Medium
Tags: picoCTF 2019, Forensics
Meta Tags: Walkthrough, Walk-through, Write-up, Writeup
Author: DANNY
 
Description:
We found this packet capture. Recover the flag.

Hints:
1. Try using a tool like Wireshark
2. What are streams?

### analysis: Get Protocol Hierarchy Statistics

In the GUI-version this can be found in the Statistics menu and then Protocol Hierarchy. Alternatively, you can use the commandline tshark version like this: We see that there are both IPv4 and IPv6 traffic and more UDP than TCP traffic for IPv4.

```bash
┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2019/Forensics/Shark_on_wire_1]
└─$ tshark -q -z io,phs -r capture.pcap

===================================================================
Protocol Hierarchy Statistics
Filter:

eth                                      frames:2317 bytes:202359
  ip                                     frames:1230 bytes:113479
    udp                                  frames:1140 bytes:107983
      ssdp                               frames:128 bytes:27137
      nbdgm                              frames:7 bytes:1731
        smb                              frames:7 bytes:1731
          mailslot                       frames:7 bytes:1731
            browser                      frames:7 bytes:1731
      llmnr                              frames:205 bytes:13924
      data                               frames:749 bytes:60996
      _ws.malformed                      frames:4 bytes:240
      mdns                               frames:47 bytes:3955
    tcp                                  frames:22 bytes:1408
    igmp                                 frames:68 bytes:4088
  ipv6                                   frames:347 bytes:44534
    udp                                  frames:280 bytes:38424
      llmnr                              frames:205 bytes:18024
      mdns                               frames:47 bytes:4895
      ssdp                               frames:7 bytes:1099
      data                               frames:21 bytes:14406
    icmpv6                               frames:67 bytes:6110
  arp                                    frames:738 bytes:44226
  lldp                                   frames:2 bytes:120
===================================================================
```

**Expected:** We see that there are both IPv4 and IPv6 traffic and more UDP than TCP traffic for IPv4.

### analysis: Follow UDP streams

Let's follow the UDP streams and look for the flag. In the GUI, right-click on any UDP-packet and then select Follow -> UDP Stream. In the new window we see the stream content displayed in the same sequence as it appeared on the network. Non-printable characters are replaced by dots. Traffic from the client to the server is colored red, while traffic from the server to the client is colored blue. Down in the lower right corner of the window you can step through the streams by increasing or decre

```bash
┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2019/Forensics/Shark_on_wire_1]
└─$ tshark -q -z "follow,udp,raw,6" -r capture.pcap

===================================================================
Follow: udp,raw
Filter: udp.stream eq 6
Node 0: {target_ip}:5000
Node 1: {target_ip}:8888
70
69
63
6f
43
54
46
7b
53
74
61
54
33
31
33
35
35
5f
36
33
36
66
36
65
36
65
7d
===================================================================
```

**Expected:** we see the stream content displayed in the same sequence as it appeared on the network.

### analysis: Follow UDP streams (command 2)

Let's follow the UDP streams and look for the flag. In the GUI, right-click on any UDP-packet and then select Follow -> UDP Stream. In the new window we see the stream content displayed in the same sequence as it appeared on the network. Non-printable characters are replaced by dots. Traffic from the client to the server is colored red, while traffic from the server to the client is colored blue. Down in the lower right corner of the window you can step through the streams by increasing or decre

```bash
┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2019/Forensics/Shark_on_wire_1]
└─$ tshark -q -z "follow,udp,raw,6" -r capture.pcap | grep -E '^[0-9a-f]{2}$'
70
69
63
6f
43
54
46
7b
53
74
61
54
33
31
33
35
35
5f
36
33
36
66
36
65
36
65
7d
```

**Expected:** we see the stream content displayed in the same sequence as it appeared on the network.

### analysis: Follow UDP streams (command 3)

Let's follow the UDP streams and look for the flag. In the GUI, right-click on any UDP-packet and then select Follow -> UDP Stream. In the new window we see the stream content displayed in the same sequence as it appeared on the network. Non-printable characters are replaced by dots. Traffic from the client to the server is colored red, while traffic from the server to the client is colored blue. Down in the lower right corner of the window you can step through the streams by increasing or decre

```bash
┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2019/Forensics/Shark_on_wire_1]
└─$ tshark -q -z "follow,udp,raw,6" -r capture.pcap | grep -E '^[0-9a-f]{2}$' | xxd -r -p
<REDACTED_FLAG>
```

**Expected:** we see the stream content displayed in the same sequence as it appeared on the network.

## Source

- Repository: `Cajac/picoCTF-Writeups`
- Path: `picoCTF_2019/Forensics/shark_on_wire_1.md`
- Commit: `294db2d7d9e1280a11735a2e0d68c72338fec598`
- URL: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoCTF_2019/Forensics/shark_on_wire_1.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
