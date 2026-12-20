# cyber defenders honeybot lab

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-8107DF7FD7ABB29D`
> Repository: tim-barc/ctf_writeups
> Original path: writeups/cyber_defenders_honeybot_lab.pdf
> Source: https://github.com/tim-barc/ctf_writeups/blob/0dde10d9fa516621040828b60a2a91584ba07515/writeups/cyber_defenders_honeybot_lab.pdf
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `network_forensics`
**Platform:** Unknown
**Difficulty:** 

## Description

HoneyBOT Lab Platform: CyberDefenders Category: Network Forensics Difficulty: Medium Tools Used: Wireshark, NetworkMiner, Zui, scdbg, VirusTotal Summary: This lab involved investigating a host vulnerable to CVE-2003-0533, a stack-based buffer overflow in certain AD service functions in LSASRV.DLL of the LSASS service. It requires you to analyse the network traffic, extract and analyse malware, and reverse engineer shellcode. I found the network forensics component of this challenge relatively easy, however, the shellcode analysis was quite difficult as it was my first time (I recommend reading other writeups for the shellcode analysis section). Scenario: A PCAP analysis exercise highlighting attacker's interactions with honeypots and how automatic exploitation works. (Note that the IP address of the victim has been changed to hide the true location.) As a soc analyst, analyze the artifac

## Concept

HoneyBOT Lab Platform: CyberDefenders Category: Network Forensics Difficulty: Medium Tools Used: Wireshark, NetworkMiner, Zui, scdbg, VirusTotal Summary: This lab involved investigating a host vulnerable to CVE-2003-0533, a stack-based buffer overflow in certain AD service functions in LSASRV.DLL of the LSASS service. It requires you to analyse the network traffic, extract and analyse malware, and reverse engineer shellcode. I found the network forensics component of this challenge relatively easy, however, the shellcode analysis was quite difficult as it was my first time (I recommend reading other writeups for the shellcode analysis section). Scenario: A PCAP analysis exercise highlighting attacker's interactions with honeypots and how automatic exploitation works. (Note that the IP address of the victim has been changed to hide the true location.) As a soc analyst, analyze the artifac

## Objective

Reproduce the documented solution for cyber defenders honeybot lab and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- TLDR:

## Tools

file, wireshark

## Phases

### analysis: TLDR:

Navigate to Statistics > Conversations > TCP and investigate traffic to unusual port numbers. If you navigate to Statistics > Conversations > TCP, we can see some interesting traffic between the victim and the threat actor over port 8884: Using the following display filter, we can narrow down on this TCP stream: • If you follow the TCP stream, we can clearly see what appears to be FTP commands, where the client (victim) is retrieving files like ssms.exe (impersonating the legitimate smss.exe bin

**Expected:** tcp.stream eq 3
...
_path=="files" source=="FTP_DATA"

## Source

- Repository: `tim-barc/ctf_writeups`
- Path: `writeups/cyber_defenders_honeybot_lab.pdf`
- Commit: `0dde10d9fa516621040828b60a2a91584ba07515`
- URL: https://github.com/tim-barc/ctf_writeups/blob/0dde10d9fa516621040828b60a2a91584ba07515/writeups/cyber_defenders_honeybot_lab.pdf

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
