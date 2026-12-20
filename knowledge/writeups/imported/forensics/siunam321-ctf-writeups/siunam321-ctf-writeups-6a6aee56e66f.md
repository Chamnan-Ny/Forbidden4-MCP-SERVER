# kNOCk kNOCk

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-C57D8B3E6DAE48AD`
> Repository: siunam321/CTF-Writeups
> Original path: PwnMe-2023-8-bits/Forensics/kNOCk-kNOCk/README.md
> Source: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/PwnMe-2023-8-bits/Forensics/kNOCk-kNOCk/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `network_forensics`
**Platform:** PwnMe 2023 8 Bits
**Difficulty:** 

## Description

198 solves / 50 points Difficulty: Intro Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆

## Concept

198 solves / 50 points Difficulty: Intro Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆

## Objective

Reproduce the documented solution for kNOCk kNOCk and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Find the flag
- Find the flag (command 2)
- Find the flag (command 3)

## Tools

file, wireshark

## Phases

### flag_recovery: Find the flag

In this challenge, we can download a file: It's a pcap (Packet capture) file! Let's open it via WireShark: We can see that there are 15144 packets. In "Statistics" -> "Protocol Hierarchy", we can see different protocols has been captured in this pcap file: In TCP protocol, there are 6 HTTP packets, and the "Media Type" is interesting to us. We can export that object: As you can see, the MalPack.deb is a Debian package. Hmm... That looks very, very sussy! Let's view it's contents without extracti

```bash
┌[siunam♥earth]-(~/ctf/PwnMe-2023-8-bits/Forensics/kNOCk-kNOCk)-[2023.05.06|13:46:34(HKT)]
└> file Intro.pcapng
Intro.pcapng: pcapng capture file - version 1.0
```

**Expected:** ┌[siunam♥earth]-(~/ctf/PwnMe-2023-8-bits/Forensics/kNOCk-kNOCk)-[2023.05.06|13:57:06(HKT)]
└> dpkg -c MalPack.deb  
drwxrwxr-x remnux/remnux     0 2023-04-13 18:50 ./
drwxrwxr-x remnux/remnux     0 2023-04-13 18:50 ./usr/
drwxrwxr-x remnux/remnux     0 2023-04-13 18:50 ./usr/local/
drwxrwxr-x remnux/remnux     0 2023-04-13 21:16 ./usr/local/bin/
-rwxrwxr-x remnux/remnux    46 2023-04-13 21:16 ./usr/local/bin/simplescript.sh

### flag_recovery: Find the flag (command 2)

In this challenge, we can download a file: It's a pcap (Packet capture) file! Let's open it via WireShark: We can see that there are 15144 packets. In "Statistics" -> "Protocol Hierarchy", we can see different protocols has been captured in this pcap file: In TCP protocol, there are 6 HTTP packets, and the "Media Type" is interesting to us. We can export that object: As you can see, the MalPack.deb is a Debian package. Hmm... That looks very, very sussy! Let's view it's contents without extracti

```bash
┌[siunam♥earth]-(~/ctf/PwnMe-2023-8-bits/Forensics/kNOCk-kNOCk)-[2023.05.06|13:46:40(HKT)]
└> wireshark Intro.pcapng
```

**Expected:** ┌[siunam♥earth]-(~/ctf/PwnMe-2023-8-bits/Forensics/kNOCk-kNOCk)-[2023.05.06|13:57:06(HKT)]
└> dpkg -c MalPack.deb  
drwxrwxr-x remnux/remnux     0 2023-04-13 18:50 ./
drwxrwxr-x remnux/remnux     0 2023-04-13 18:50 ./usr/
drwxrwxr-x remnux/remnux     0 2023-04-13 18:50 ./usr/local/
drwxrwxr-x remnux/remnux     0 2023-04-13 21:16 ./usr/local/bin/
-rwxrwxr-x remnux/remnux    46 2023-04-13 21:16 ./usr/local/bin/simplescript.sh

### flag_recovery: Find the flag (command 3)

In this challenge, we can download a file: It's a pcap (Packet capture) file! Let's open it via WireShark: We can see that there are 15144 packets. In "Statistics" -> "Protocol Hierarchy", we can see different protocols has been captured in this pcap file: In TCP protocol, there are 6 HTTP packets, and the "Media Type" is interesting to us. We can export that object: As you can see, the MalPack.deb is a Debian package. Hmm... That looks very, very sussy! Let's view it's contents without extracti

```bash
┌[siunam♥earth]-(~/ctf/PwnMe-2023-8-bits/Forensics/kNOCk-kNOCk)-[2023.05.06|13:52:11(HKT)]
└> file MalPack.deb
MalPack.deb: Debian binary package (format 2.0), with control.tar.xz, data compression xz
```

**Expected:** ┌[siunam♥earth]-(~/ctf/PwnMe-2023-8-bits/Forensics/kNOCk-kNOCk)-[2023.05.06|13:57:06(HKT)]
└> dpkg -c MalPack.deb  
drwxrwxr-x remnux/remnux     0 2023-04-13 18:50 ./
drwxrwxr-x remnux/remnux     0 2023-04-13 18:50 ./usr/
drwxrwxr-x remnux/remnux     0 2023-04-13 18:50 ./usr/local/
drwxrwxr-x remnux/remnux     0 2023-04-13 21:16 ./usr/local/bin/
-rwxrwxr-x remnux/remnux    46 2023-04-13 21:16 ./usr/local/bin/simplescript.sh

## Source

- Repository: `siunam321/CTF-Writeups`
- Path: `PwnMe-2023-8-bits/Forensics/kNOCk-kNOCk/README.md`
- Commit: `da3d58ac75cd60100efc9c824c55750688cd238e`
- URL: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/PwnMe-2023-8-bits/Forensics/kNOCk-kNOCk/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
