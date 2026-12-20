# 3260 - Pentesting ISCSI

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-42609AEF2E0811EE`
> Repository: shishirsub10/hacktricks
> Original path: network-services-pentesting/3260-pentesting-iscsi.md
> Source: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/network-services-pentesting/3260-pentesting-iscsi.md
> License: custom/see LICENSE
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `path_traversal`
**Platform:** Unknown
**Difficulty:** 

## Description

From Wikipedia: In computing, iSCSI is an acronym for Internet Small Computer Systems Interface, an Internet Protocol (IP)-based storage networking standard for linking data storage facilities. It provides block-level access to storage devices by carrying SCSI commands over a TCP/IP network. iSCSI is used to facilitate data transfers over intranets and to manage storage over long distances. It can be used to transmit data over local area networks (LANs), wide area networks (WANs), or the Internet and can enable location-independent data storage and retrieval. The protocol allows clients (called initiators) to send SCSI commands (CDBs) to storage devices (targets) on remote servers. It is a s

## Concept

From Wikipedia: In computing, iSCSI is an acronym for Internet Small Computer Systems Interface, an Internet Protocol (IP)-based storage networking standard for linking data storage facilities. It provides block-level access to storage devices by carrying SCSI commands over a TCP/IP network. iSCSI is used to facilitate data transfers over intranets and to manage storage over long distances. It can be used to transmit data over local area networks (LANs), wide area networks (WANs), or the Internet and can enable location-independent data storage and retrieval. The protocol allows clients (called initiators) to send SCSI commands (CDBs) to storage devices (targets) on remote servers. It is a s

## Objective

Reproduce the documented solution for 3260 - Pentesting ISCSI and recover the flag.

## Prerequisites

- Install: sudo apt-get install open-iscsi

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Basic Information
- Enumeration
- [Mount ISCSI on Linux](https://www.synology.com/en-us/knowledgebase/DSM/tutorial/Virtualization/How\_to\_set\_up\_and\_use\_iSCSI\_target\_on\_Linux)
- Manual enumeration

## Tools

nmap, file, radare2

## Phases

### analysis: Basic Information

From Wikipedia: In computing, iSCSI is an acronym for Internet Small Computer Systems Interface, an Internet Protocol (IP)-based storage networking standard for linking data storage facilities. It provides block-level access to storage devices by carrying SCSI commands over a TCP/IP network. iSCSI is used to facilitate data transfers over intranets and to manage storage over long distances. It can be used to transmit data over local area networks (LANs), wide area networks (WANs), or the Interne

**Expected:** PORT     STATE SERVICE VERSION
3260/tcp open  iscsi?

### enumeration: Enumeration

This script will indicate if authentication is required.

```bash
nmap -sV --script=iscsi-info -p 3260 192.168.xx.xx
```

### analysis: [Mount ISCSI on Linux](https://www.synology.com/en-us/knowledgebase/DSM/tutorial/Virtualization/How\_to\_set\_up\_and\_use\_iSCSI\_target\_on\_Linux)

Note: You may find that when your targets are discovered, they are listed under a different IP address. This tends to happen if the iSCSI service is exposed via NAT or a virtual IP. In cases like these, iscsiadmin will fail to connect. This requires two tweaks: one to the directory name of the node automatically created by your discovery activities, and one to the default file contained within this directory. For example, you are trying to connect to an iSCSI target on {target_ip} at port 32

```bash
/etc/iscsi/nodes/iqn.1992-05.com.emc:fl1001433000190000-3-vnxe/{target_ip}\,3260\,1/
```

**Expected:** iscsiadm -m discovery -t sendtargets -p {target_ip}:3260
{target_ip}:3260,1 iqn.1992-05.com.emc:fl1001433000190000-3-vnxe
[...]

### enumeration: **Manual enumeration**

Example from iscsiadm docs: First of all you need to discover the targets name behind the IP: _Note that it will show the IP and port of the interfaces where you can reach those targets. It can even show internal IPs or different IPs from the one you used._ Then you catch the 2nd part of the printed string of each line (_iqn.1992-05.com.emc:fl1001433000190000-3-vnxe_ from the first line) and try to login: Then, you can logout using –logout We can find more information about it by just using with

```bash
sudo apt-get install open-iscsi
```

**Expected:** iscsiadm -m discovery -t sendtargets -p {target_ip}:3260
{target_ip}:3260,1 iqn.1992-05.com.emc:fl1001433000190000-3-vnxe
[2a01:211:7b7:1223:211:32ff:fea9:fab9]:3260,1 iqn.2000-01.com.synology:asd3.Target-1.d0280fd382
[fe80::211:3232:fab9:1223]:3260,1 iqn.2000-01.com.synology:Oassdx.Target-1.d0280fd382

### enumeration: **Manual enumeration** (command 2)

Example from iscsiadm docs: First of all you need to discover the targets name behind the IP: _Note that it will show the IP and port of the interfaces where you can reach those targets. It can even show internal IPs or different IPs from the one you used._ Then you catch the 2nd part of the printed string of each line (_iqn.1992-05.com.emc:fl1001433000190000-3-vnxe_ from the first line) and try to login: Then, you can logout using –logout We can find more information about it by just using with

```bash
iscsiadm -m node --targetname="iqn.1992-05.com.emc:fl1001433000190000-3-vnxe" -p {target_ip}:3260 --login
Logging in to [iface: default, target: iqn.1992-05.com.emc:fl1001433000190000-3-vnxe, portal: {target_ip},3260] (multiple)
Login to [iface: default, target: iqn.1992-05.com.emc:fl1001433000190000-3-vnxe, portal: {target_ip},3260] successful.
```

**Expected:** iscsiadm -m discovery -t sendtargets -p {target_ip}:3260
{target_ip}:3260,1 iqn.1992-05.com.emc:fl1001433000190000-3-vnxe
[2a01:211:7b7:1223:211:32ff:fea9:fab9]:3260,1 iqn.2000-01.com.synology:asd3.Target-1.d0280fd382
[fe80::211:3232:fab9:1223]:3260,1 iqn.2000-01.com.synology:Oassdx.Target-1.d0280fd382

### enumeration: **Manual enumeration** (command 3)

Example from iscsiadm docs: First of all you need to discover the targets name behind the IP: _Note that it will show the IP and port of the interfaces where you can reach those targets. It can even show internal IPs or different IPs from the one you used._ Then you catch the 2nd part of the printed string of each line (_iqn.1992-05.com.emc:fl1001433000190000-3-vnxe_ from the first line) and try to login: Then, you can logout using –logout We can find more information about it by just using with

```bash
iscsiadm -m node --targetname="iqn.1992-05.com.emc:fl1001433000190000-3-vnxe" -p {target_ip}:3260 --logout
Logging out of session [sid: 6, target: iqn.1992-05.com.emc:fl1001433000190000-3-vnxe, portal: {target_ip},3260]
Logout of [sid: 6, target: iqn.1992-05.com.emc:fl1001433000190000-3-vnxe, portal: {target_ip},3260] successful.
```

**Expected:** iscsiadm -m discovery -t sendtargets -p {target_ip}:3260
{target_ip}:3260,1 iqn.1992-05.com.emc:fl1001433000190000-3-vnxe
[2a01:211:7b7:1223:211:32ff:fea9:fab9]:3260,1 iqn.2000-01.com.synology:asd3.Target-1.d0280fd382
[fe80::211:3232:fab9:1223]:3260,1 iqn.2000-01.com.synology:Oassdx.Target-1.d0280fd382

## Source

- Repository: `shishirsub10/hacktricks`
- Path: `network-services-pentesting/3260-pentesting-iscsi.md`
- Commit: `fcad8c5032a6cd8acbc7efe7ec98c91c36953915`
- URL: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/network-services-pentesting/3260-pentesting-iscsi.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
