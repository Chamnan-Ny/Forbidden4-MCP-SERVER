# Challenge 2

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-F0FCCECE7698D777`
> Repository: Dvd848/CTFs
> Original path: 2020_Hoshen/Challenge2.md
> Source: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2020_Hoshen/Challenge2.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `network_forensics`
**Platform:** 2020 Hoshen
**Difficulty:** 

## Description

After finishing Challenge 1 and extracting the encrypted PCAP file, we can start Challenge 2. At some point the creators uploaded a new version of decrypt.rar.rar with the following README file: After opening challenge2.pcap.rar, please send to our mail the md5 of the pcap as a flag. The pcap contains evidence of an attack in a private network we were hired to research. You should find the outer IP address of the attacker by investigating malicious activity. This challeng will require you to think out of the box, good luck.

## Concept

After finishing Challenge 1 and extracting the encrypted PCAP file, we can start Challenge 2. At some point the creators uploaded a new version of decrypt.rar.rar with the following README file: After opening challenge2.pcap.rar, please send to our mail the md5 of the pcap as a flag. The pcap contains evidence of an attack in a private network we were hired to research. You should find the outer IP address of the attacker by investigating malicious activity. This challeng will require you to think out of the box, good luck.

## Objective

Reproduce the documented solution for Challenge 2 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution
- Solution (command 2)
- Solution (command 3)

## Tools

python, file, foremost, tshark

## Phases

### exploitation: Solution

Let's take a look at the PCAP file: We have ~200,000 frames and lots of different protocols. However, apart from a handful of messages, most messages were sent in the internal network. We are looking for an external IP, and the few external IPs in the capture did not seem related. The first things that seems worth investigation is the SMB session. There are lots of SMB messages, for example: The SMB session included many directory listings, some unimportant file reads and the following write to

```bash
root@kali:/media/sf_CTFs/hoshen/2# tshark -qz io,phs -r Challenge2.pcapng
Running as user "root" and group "root". This could be dangerous.

===================================================================
Protocol Hierarchy Statistics
Filter:

eth                                      frames:212107 bytes:148758200
  arp                                    frames:3542 bytes:209514
  ip                                     frames:205803 bytes:148291639
    tcp                                  frames:180934 bytes:145976750
      ssl                                frames:46939 bytes:41069107
        tcp.segments                     frames:18609 bytes:24518037
          ssl                            frames:10615 bytes:15126013
      data                               frames:114 bytes:7019
      nbss                               frames:26001 bytes:9905038
        smb2                             frames:25992 bytes:9903504
          smb2                           frames:4088 bytes:2106738
            tcp.segments                 frames:554 bytes:332248
            smb2                         frames:98 bytes:64221
              tcp.segments               frames:38 bytes:30236
          nbss                           frames:7 bytes:2306
            smb2                         frames:7 bytes:2306
              nbss                       frames:1 bytes:473
                smb2                     frames:1 bytes:473
                  nbss                   frames:1 bytes:473
                    smb2                 frames:1 bytes:473
          tcp.segments                   frames:24 bytes:26784
          dcerpc                         frames:4 bytes:1200
            srvsvc                       frames:2 bytes:616
              dcerpc                     frames:1 bytes:350
                srvsvc                   frames:1 bytes:350
          data                           frames:6379 bytes:4465331
            tcp.segments                 frames:2851 bytes:1329327
        smb                              frames:7 bytes:1419
    udp                                  frames:7766 bytes:1049528
      bootp                              frames:862 bytes:397908
      llmnr                              frames:3092 bytes:204261
      nbns                               frames:2720 bytes:250570
      ssdp                               frames:618 bytes:122750
      data                               frames:46 bytes:3772
      dns                                frames:254 bytes:28592
      nbdgm                              frames:168 bytes:40843
        smb                              frames:168 bytes:40843
          mailslot                       frames:168 bytes:40843
            browser                      frames:168 bytes:40843
      mdns                               frames:6 bytes:832
    icmp                                 frames:17093 bytes:1264821
    igmp                                 frames:10 bytes:540
  loop                                   frames:
```

**Expected:** icmp                                 frames:17093 bytes:1264821
...
FF D8 FF E0 ?? ?? 4A 46 49 46 00

### exploitation: Solution (command 2)

Let's take a look at the PCAP file: We have ~200,000 frames and lots of different protocols. However, apart from a handful of messages, most messages were sent in the internal network. We are looking for an external IP, and the few external IPs in the capture did not seem related. The first things that seems worth investigation is the SMB session. There are lots of SMB messages, for example: The SMB session included many directory listings, some unimportant file reads and the following write to

```bash
root@kali:/media/sf_CTFs/hoshen/2# tshark -nr Challenge2.pcapng  -Y 'smb2' | head
Running as user "root" and group "root". This could be dangerous.
 1014  29.590037    {target_ip} → {target_ip}   SMB2 290 Create Request File: desktop.ini 49884 445
 1015  29.591128   {target_ip} → {target_ip}    SMB2 131 Create Response, Error: STATUS_OBJECT_NAME_NOT_FOUND 445 49884
 1140  31.593770    {target_ip} → {target_ip}   SMB2 362 Create Request File: Teams\Network Forensics\Miscellanesous\CHALLENGE\answers\sender.py 49884 445
 1141  31.594948   {target_ip} → {target_ip}    SMB2 298 Create Response File: Teams\Network Forensics\Miscellanesous\CHALLENGE\answers\sender.py 445 49884
 1142  31.595244    {target_ip} → {target_ip}   SMB2 275 GetInfo Request FS_INFO/FileFsVolumeInformation File: Teams\Network Forensics\Miscellanesous\CHALLENGE\answers\sender.py;GetInfo Request FS_INFO/FileFsAttributeInformation File: Teams\Network Forensics\Miscellanesous\CHALLENGE\answers\sender.py 49884 445
 1143  31.596260   {target_ip} → {target_ip}    SMB2 250 GetInfo Response;GetInfo Response 445 49884
 1144  31.596339    {target_ip} → {target_ip}   SMB2 162 GetInfo Request FILE_INFO/SMB2_FILE_EA_INFO File: Teams\Network Forensics\Miscellanesous\CHALLENGE\answers\sender.py 49884 445
 1145  31.597147   {target_ip} → {target_ip}    SMB2 134 GetInfo Response 445 49884
 1146  31.597249    {target_ip} → {target_ip}   SMB2 146 Close Request File: Teams\Network Forensics\Miscellanesous\CHALLENGE\answers\sender.py 49884 445
 1147  31.598073   {target_ip} → {target_ip}    SMB2 182 Close Response 445 49884
```

**Expected:** icmp                                 frames:17093 bytes:1264821
...
FF D8 FF E0 ?? ?? 4A 46 49 46 00

### exploitation: Solution (command 3)

Let's take a look at the PCAP file: We have ~200,000 frames and lots of different protocols. However, apart from a handful of messages, most messages were sent in the internal network. We are looking for an external IP, and the few external IPs in the capture did not seem related. The first things that seems worth investigation is the SMB session. There are lots of SMB messages, for example: The SMB session included many directory listings, some unimportant file reads and the following write to

```bash
root@kali:/media/sf_CTFs/hoshen/2# tshark -nr Challenge2.pcapng  -Y 'smb2.write_length > 0'
Running as user "root" and group "root". This could be dangerous.
108802 1504.579445    {target_ip} → {target_ip}   DCERPC 330 Bind: call_id: 2, Fragment: Single, 3 context items: SRVSVC V3.0 (32bit NDR), SRVSVC V3.0 (64bit NDR), SRVSVC V3.0 (6cb71c2c-9812-4540-0300-000000000000) 49884 445
109263 1517.490219    {target_ip} → {target_ip}   SMB2 192 Write Request Len:22 Off:0 File: Teams\Network Forensics\Miscellanesous\skid.txt 49884 445
root@kali:/media/sf_CTFs/hoshen/2# tshark -nr Challenge2.pcapng  -Y 'frame.number==109263'  -T fields -e data.text -o data.show_as_text:TRUE
Running as user "root" and group "root". This could be dangerous.
you will never succeed
```

**Expected:** icmp                                 frames:17093 bytes:1264821
...
FF D8 FF E0 ?? ?? 4A 46 49 46 00

## Source

- Repository: `Dvd848/CTFs`
- Path: `2020_Hoshen/Challenge2.md`
- Commit: `eaad41f2cb9679fd9be8ce6ab36018ec48008228`
- URL: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2020_Hoshen/Challenge2.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
