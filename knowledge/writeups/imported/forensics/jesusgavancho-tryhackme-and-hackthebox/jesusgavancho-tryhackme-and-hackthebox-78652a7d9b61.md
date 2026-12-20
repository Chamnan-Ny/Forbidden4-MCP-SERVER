# Wireshark Packet Operations

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-8D01F3FFE8592AA9`
> Repository: jesusgavancho/TryHackMe_and_HackTheBox
> Original path: Wireshark Packet Operations.md
> Source: https://github.com/jesusgavancho/TryHackMe_and_HackTheBox/blob/79a1966038832fba66dd39cfa0d8a08622530192/Wireshark%20Packet%20Operations.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `network_forensics`
**Platform:** Unknown
**Difficulty:** 

## Description

In this room, we will cover the fundamentals of packet analysis with Wireshark and investigate the event of interest at the packet-level. Note that this is the second room of the Wireshark room trio, and it is suggested to visit the first room (Wireshark: The Basics) to practice and refresh your Wireshark skills before starting this one. In the first room, we covered the basics of the Wireshark by focusing on how it operates and how to use it to investigate traffic captures. In this room, we will cover advanced features of the Wireshark by focusing on packet-level details with Wireshark statistics, filters, operators and functions. Note: A VM is attached to this room. You don't need SSH or R

## Concept

In this room, we will cover the fundamentals of packet analysis with Wireshark and investigate the event of interest at the packet-level. Note that this is the second room of the Wireshark room trio, and it is suggested to visit the first room (Wireshark: The Basics) to practice and refresh your Wireshark skills before starting this one. In the first room, we covered the basics of the Wireshark by focusing on how it operates and how to use it to investigate traffic captures. In this room, we will cover advanced features of the Wireshark by focusing on packet-level details with Wireshark statistics, filters, operators and functions. Note: A VM is attached to this room. You don't need SSH or R

## Objective

Reproduce the documented solution for Wireshark Packet Operations and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Introduction
- Statistics | Summary

## Tools

nmap, netcat, file, wireshark

## Phases

### analysis: Introduction

In this room, we will cover the fundamentals of packet analysis with Wireshark and investigate the event of interest at the packet-level. Note that this is the second room of the Wireshark room trio, and it is suggested to visit the first room (Wireshark: The Basics) to practice and refresh your Wireshark skills before starting this one. In the first room, we covered the basics of the Wireshark by focusing on how it operates and how to use it to investigate traffic captures. In this room, we wil

Documented artifact:
┌──(kali㉿kali)-[~]
└─$ nc -nvlp 4444 > Exercise.pcapng
Ncat: Version 7.92 ( https://nmap.org/ncat )
Ncat: Listening on :::4444
Ncat: Listening on 0.0.0.0:4444
Ncat: Connection from {target_ip}.
Ncat: Connection from {target_ip}:39626.
^C
                                                                                                             
┌──(kali㉿kali)-[~]
└─$ ls -lah Exercise.pcapng
-rw-r--r-- 1 kali kali 118M Oct  9 15:58 Exercise.pcapng

nc {target_ip} 4444 < Exercise.pcapng

**Expected:** Show Split View button at the top right of this room page to show it.

### analysis: Statistics | Summary

Statistics This menu provides multiple statistics options ready to investigate to help users see the big picture in terms of the scope of the traffic, available protocols, endpoints and conversations, and some protocol-specific details like DHCP, DNS and HTTP/2. For a security analyst, it is crucial to know how to utilise the statical information. This section provides a quick summary of the processed pcap, which will help analysts create a hypothesis for an investigation. You can use the "Stati

Documented artifact:
create an account in MaxMind then download country,city and asm(gzip) to use

┌──(kali㉿kali)-[~/Downloads]
└─$ mv GeoLite2-Country_20221007.tar.gz ../wireshark_op                             
                                                                                                             
┌──(kali㉿kali)-[~/Downloads]
└─$ cd ../wireshark_op     
                                                                                                             
┌──(kali㉿kali)-[~/wireshark_op]
└─$ ls
Exercise.pcapng        GeoLite2-ASN_20221007.tar.gz   GeoLite2-Country_20221007.tar.gz
GeoLite2-ASN_20221007  GeoLite2-City_20221007.tar.gz
                                                                                                             
┌──(kali㉿kali)-[~/wireshark_op]
└─$ tar -xf GeoLite2-City_20221007.tar.gz 
                                                                                                             
┌──(kali㉿kali)-[~/wireshark_op]
└─

## Source

- Repository: `jesusgavancho/TryHackMe_and_HackTheBox`
- Path: `Wireshark Packet Operations.md`
- Commit: `79a1966038832fba66dd39cfa0d8a08622530192`
- URL: https://github.com/jesusgavancho/TryHackMe_and_HackTheBox/blob/79a1966038832fba66dd39cfa0d8a08622530192/Wireshark%20Packet%20Operations.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
