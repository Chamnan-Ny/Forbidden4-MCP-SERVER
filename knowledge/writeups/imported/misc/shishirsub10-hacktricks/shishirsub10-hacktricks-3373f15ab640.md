# 123/udp - Pentesting NTP

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-64FCB2223DD57C29`
> Repository: shishirsub10/hacktricks
> Original path: network-services-pentesting/pentesting-ntp.md
> Source: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/network-services-pentesting/pentesting-ntp.md
> License: custom/see LICENSE
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

Purpose: Syncs device clocks over networks. Importance: Critical for security, logging, and operations. Security Measures: Use trusted NTP sources with authentication. Limit NTP server network access. Monitor synchronization for signs of tampering. Default port: 123/udp

## Concept

Purpose: Syncs device clocks over networks. Importance: Critical for security, logging, and operations. Security Measures: Use trusted NTP sources with authentication. Limit NTP server network access. Monitor synchronization for signs of tampering. Default port: 123/udp

## Objective

Reproduce the documented solution for 123/udp - Pentesting NTP and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Summary & Security Tips:
- NTP Amplification Attack
- HackTricks Automatic Commands

## Tools

nmap

## Phases

### analysis: Summary & Security Tips:

Purpose: Syncs device clocks over networks. Importance: Critical for security, logging, and operations. Security Measures: Use trusted NTP sources with authentication. Limit NTP server network access. Monitor synchronization for signs of tampering. Default port: 123/udp

**Expected:** PORT    STATE SERVICE REASON
123/udp open  ntp     udp-response

### exploitation: NTP Amplification Attack

How NTP DDoS Attack Works The NTP protocol, using UDP, allows for operation without the need for handshake procedures, unlike TCP. This characteristic is exploited in NTP DDoS amplification attacks. Here, attackers create packets with a fake source IP, making it seem as if the attack requests come from the victim. These packets, initially small, prompt the NTP server to respond with much larger data volumes, amplifying the attack. The _MONLIST_ command, despite its rare use, can report the last

```bash
ntpdc -n -c monlist
```

### analysis: HackTricks Automatic Commands

​ Join HackenProof Discord server to communicate with experienced hackers and bug bounty hunters! Hacking Insights\ Engage with content that delves into the thrill and challenges of hacking Real-Time Hack News\ Keep up-to-date with fast-paced hacking world through real-time news and insights Latest Announcements\ Stay informed with the newest bug bounties launching and crucial platform updates Join us on Discord and start collaborating with top hackers today! Learn AWS hacking from zero to hero

Documented artifact:
Protocol_Name: NTP    #Protocol Abbreviation if there is one.
Port_Number:  123     #Comma separated if there is more than one.
Protocol_Description: Network Time Protocol         #Protocol Abbreviation Spelled out

Entry_1:
  Name: Notes
  Description: Notes for NTP
  Note: |
    The Network Time Protocol (NTP) ensures computers and network devices across variable-latency networks sync their clocks accurately. It's vital for maintaining precise timekeeping in IT operations, security, and logging. NTP's accuracy is essential, but it also poses security risks if not properly managed. 

    https://book.hacktricks.xyz/pentesting/pentesting-ntp

Entry_2:
  Name: Nmap
  Description: Enumerate NTP
  Command: nmap -sU -sV --script "ntp* and (discovery or vuln) and not (dos or brute)" -p 123 {IP}

## Source

- Repository: `shishirsub10/hacktricks`
- Path: `network-services-pentesting/pentesting-ntp.md`
- Commit: `fcad8c5032a6cd8acbc7efe7ec98c91c36953915`
- URL: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/network-services-pentesting/pentesting-ntp.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
