# Wireshark twoo twooo two twoo...

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-F94F54C683AE8544`
> Repository: Cajac/picoCTF-Writeups
> Original path: picoCTF_2021/Forensics/Wireshark_twoo_twooo_two_twoo.md
> Source: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoCTF_2021/Forensics/Wireshark_twoo_twooo_two_twoo.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `network_forensics`
**Platform:** picoCTF
**Difficulty:** medium

## Description

Challenge link: https://learn.cylabacademy.org/library/110

## Concept

Challenge link: https://learn.cylabacademy.org/library/110

## Objective

Reproduce the documented solution for Wireshark twoo twooo two twoo... and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Challenge information
- Get an overview of the traffic
- Looking for suspicious traffic
- Extracting the data

## Tools

wireshark, tshark

## Phases

### analysis: Challenge information

Challenge link: https://learn.cylabacademy.org/library/110

**Expected:** Level: Medium
Points: 100
Tags: picoCTF 2021, Forensics
Meta Tags: Walkthrough, Walk-through, Write-up, Writeup
Author: DYLAN

Description:
Can you find the flag? 
shark2.pcapng.

Hints:
1. Did you really find _the_ flag?
2. Look for traffic that seems suspicious.

### analysis: Get an overview of the traffic

We start by getting an overview of the traffic with Protocol Hierarchy Statistics using the commandline version of Wireshark - tshark

```bash
┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2021/Forensics/Wireshark_twoo_twooo_two_twoo]
└─$ tshark -q -z io,phs -r shark2.pcapng

===================================================================
Protocol Hierarchy Statistics
Filter:

eth                                      frames:4831 bytes:3355920
  ip                                     frames:4829 bytes:3355822
    tcp                                  frames:3276 bytes:3120750
      tls                                frames:71 bytes:115780
        tcp.segments                     frames:2 bytes:6576
      http                               frames:802 bytes:1879844
        tcp.segments                     frames:299 bytes:1605841
        mime_multipart                   frames:309 bytes:194144
          tcp.segments                   frames:309 bytes:194144
        data-text-lines                  frames:91 bytes:23987
          tcp.segments                   frames:90 bytes:23696
        xml                              frames:1 bytes:579
    udp                                  frames:1553 bytes:235072
      gquic                              frames:41 bytes:11668
      dns                                frames:1512 bytes:223404
  arp                                    frames:2 bytes:98
===================================================================
```

### analysis: Looking for suspicious traffic

Looking for something suspicious as suggested in the hint I first checked the gquic traffic but didn't see anything that stood out. Next, I checked the DNS traffic where I found something that looked like Base64-encoded data at the beginning of the DNS-queries

```bash
┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2021/Forensics/Wireshark_twoo_twooo_two_twoo]
└─$ tshark -r shark2.pcapng -Y dns | head
  791   7.931626 {target_ip} → {target_ip}      DNS 93 Standard query 0x76aa A lDqoR16q.reddshrimpandherring.com
  792   7.943025      {target_ip} → {target_ip} DNS 166 Standard query response 0x76aa No such name A lDqoR16q.reddshrimpandherring.com SOA a.gtld-servers.net
  793   7.947216 {target_ip} → {target_ip}      DNS 131 Standard query 0xcdd5 A lDqoR16q.reddshrimpandherring.com.us-west-1.ec2-utilities.amazonaws.com
  794   7.957680      {target_ip} → {target_ip} DNS 203 Standard query response 0xcdd5 No such name A lDqoR16q.reddshrimpandherring.com.us-west-1.ec2-utilities.amazonaws.com SOA pdns1.ultradns.net
  795   7.958549 {target_ip} → {target_ip}      DNS 109 Standard query 0x5d2d A lDqoR16q.reddshrimpandherring.com.windomain.local
  796   7.967998      {target_ip} → {target_ip} DNS 184 Standard query response 0x5d2d No such name A lDqoR16q.reddshrimpandherring.com.windomain.local SOA a.root-servers.net
  797   7.968981 {target_ip} → {target_ip}      DNS 93 Standard query 0xc847 A 1Th0dQuT.reddshrimpandherring.com
  798   8.049550      {target_ip} → {target_ip} DNS 166 Standard query response 0xc847 No such name A 1Th0dQuT.reddshrimpandherring.com SOA a.gtld-servers.net
  799   8.050527 {target_ip} → {target_ip}      DNS 131 Standard query 0x21a5 A 1Th0dQuT.reddshrimpandherring.com.us-west-1.ec2-utilities.amazonaws.com
  800   8.061483      {target_ip} → {target_ip} DNS 205 Standard query response 0x21a5 No such name A 1Th0dQuT.reddshrimpandherring.com.us-west-1.ec2-utilities.amazonaws.com SOA dns-external-master.amazon.com
```

### exfiltration: Extracting the data

Extracting only the query name field for the traffic to {target_ip} I got Let's extracted only the first part of the queries

```bash
┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2021/Forensics/Wireshark_twoo_twooo_two_twoo]
└─$ tshark -r shark2.pcapng -Y "dns && ip.dst=={target_ip}" -T fields -e dns.qry.name
cGljb0NU.reddshrimpandherring.com
cGljb0NU.reddshrimpandherring.com.us-west-1.ec2-utilities.amazonaws.com
cGljb0NU.reddshrimpandherring.com.windomain.local
RntkbnNf.reddshrimpandherring.com
RntkbnNf.reddshrimpandherring.com.us-west-1.ec2-utilities.amazonaws.com
RntkbnNf.reddshrimpandherring.com.windomain.local
M3hmMWxf.reddshrimpandherring.com
M3hmMWxf.reddshrimpandherring.com.us-west-1.ec2-utilities.amazonaws.com
M3hmMWxf.reddshrimpandherring.com.windomain.local
ZnR3X2Rl.reddshrimpandherring.com
ZnR3X2Rl.reddshrimpandherring.com.us-west-1.ec2-utilities.amazonaws.com
ZnR3X2Rl.reddshrimpandherring.com.windomain.local
YWRiZWVm.reddshrimpandherring.com
YWRiZWVm.reddshrimpandherring.com.us-west-1.ec2-utilities.amazonaws.com
YWRiZWVm.reddshrimpandherring.com.windomain.local
fQ==.reddshrimpandherring.com
fQ==.reddshrimpandherring.com.us-west-1.ec2-utilities.amazonaws.com
fQ==.reddshrimpandherring.com.windomain.local
fQ==.reddshrimpandherring.com
fQ==.reddshrimpandherring.com.us-west-1.ec2-utilities.amazonaws.com
fQ==.reddshrimpandherring.com.windomain.local
```

### exfiltration: Extracting the data (command 2)

Extracting only the query name field for the traffic to {target_ip} I got Let's extracted only the first part of the queries

```bash
┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2021/Forensics/Wireshark_twoo_twooo_two_twoo]
└─$ tshark -r shark2.pcapng -Y "dns && ip.dst=={target_ip}" -T fields -e dns.qry.name | cut -d '.' -f1 | uniq
cGljb0NU
RntkbnNf
M3hmMWxf
ZnR3X2Rl
YWRiZWVm
fQ==
```

### flag_recovery: Get the flag

Finally, we combine the parts and base64-decode the result to get the flag For additional information, please see the references below.

```bash
┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2021/Forensics/Wireshark_twoo_twooo_two_twoo]
└─$ tshark -r shark2.pcapng -Y "dns && ip.dst=={target_ip}" -T fields -e dns.qry.name | cut -d '.' -f1 | uniq | tr -d '\n' | base64 -d
<REDACTED_FLAG>
```

## Source

- Repository: `Cajac/picoCTF-Writeups`
- Path: `picoCTF_2021/Forensics/Wireshark_twoo_twooo_two_twoo.md`
- Commit: `294db2d7d9e1280a11735a2e0d68c72338fec598`
- URL: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoCTF_2021/Forensics/Wireshark_twoo_twooo_two_twoo.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
