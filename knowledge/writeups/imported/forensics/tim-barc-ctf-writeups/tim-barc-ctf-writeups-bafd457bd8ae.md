# cyber defenders packetmaze lab

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-830CAEFA912ED235`
> Repository: tim-barc/ctf_writeups
> Original path: writeups/cyber_defenders_packetmaze_lab.pdf
> Source: https://github.com/tim-barc/ctf_writeups/blob/0dde10d9fa516621040828b60a2a91584ba07515/writeups/cyber_defenders_packetmaze_lab.pdf
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `network_forensics`
**Platform:** Unknown
**Difficulty:** 

## Description

PacketMaze Lab Platform: CyberDefenders Category: Network Forensics Difficulty: Medium Tools Used: Wireshark, NetworkMiner Summary: This challenge involved investigating a packet capture using Wireshark and NetworkMiner. I didn’t find it that enjoyable, however, it is a good way to practice your Wireshark skills. Scenario: A company's internal server has been flagged for unusual network activity, with multiple outbound connections to an unknown external IP. Initial analysis suggests possible data exfiltration. Investigate the provided network logs to determine the source and method of compromise. What is the FTP password? To find the FTP password, we can use NetworkMiner and look at the ‘Credentials’ tab. First, we need to convert the pcapng file into a pcap file that can work with the free version of NetworkMiner. To do so, open the pcapng with Wireshark, save the file and make sure to

## Concept

PacketMaze Lab Platform: CyberDefenders Category: Network Forensics Difficulty: Medium Tools Used: Wireshark, NetworkMiner Summary: This challenge involved investigating a packet capture using Wireshark and NetworkMiner. I didn’t find it that enjoyable, however, it is a good way to practice your Wireshark skills. Scenario: A company's internal server has been flagged for unusual network activity, with multiple outbound connections to an unknown external IP. Initial analysis suggests possible data exfiltration. Investigate the provided network logs to determine the source and method of compromise. What is the FTP password? To find the FTP password, we can use NetworkMiner and look at the ‘Credentials’ tab. First, we need to convert the pcapng file into a pcap file that can work with the free version of NetworkMiner. To do so, open the pcapng with Wireshark, save the file and make sure to

## Objective

Reproduce the documented solution for cyber defenders packetmaze lab and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- FTP:

## Tools

file, exiftool, wireshark

## Phases

### analysis: FTP:

Alternatively, if you navigate to Tools > Credentials in Wireshark: You can see that Wireshark found three usernames: If you click on the first packet number (500), we can see the password in cleartext: Answer: AfricaCTF2021 What is the IPv6 address of the DNS server used by {target_ip}? I started by searching for all DNS requests originating from {target_ip} using the following display filter: • There are 6 results, all being sent to the destination host {target_ip}: If you take note of the

```bash
exiftool 20210429_152157.jpg | grep -i model
```

**Expected:** ip.src == {target_ip} and dns
...
eth.addr==c8:09:a8:57:47:93
...
ipv6.addr==fe80::b011:ed39:8665:3b0a &&
ipv6.addr==fe80::c80b:adff:feaa:1db7
...
tls.handshake.session_id ==
da4a0000342e4b73459d7360b4bea971cc303ac18d29b99067e46d16cc07f4ff
...
frame contains "protonmail.com"
...
http and ip.addr == {target_ip}

## Source

- Repository: `tim-barc/ctf_writeups`
- Path: `writeups/cyber_defenders_packetmaze_lab.pdf`
- Commit: `0dde10d9fa516621040828b60a2a91584ba07515`
- URL: https://github.com/tim-barc/ctf_writeups/blob/0dde10d9fa516621040828b60a2a91584ba07515/writeups/cyber_defenders_packetmaze_lab.pdf

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
