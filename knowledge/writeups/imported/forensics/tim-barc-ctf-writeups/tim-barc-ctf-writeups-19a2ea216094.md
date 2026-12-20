# cyber defenders hawkeye lab

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-A66121C8E673DCB1`
> Repository: tim-barc/ctf_writeups
> Original path: writeups/cyber_defenders_hawkeye_lab.pdf
> Source: https://github.com/tim-barc/ctf_writeups/blob/0dde10d9fa516621040828b60a2a91584ba07515/writeups/cyber_defenders_hawkeye_lab.pdf
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `network_forensics`
**Platform:** Unknown
**Difficulty:** 

## Description

HawkEye Lab Platform: CyberDefenders Category: Network Forensics Difficulty: Medium Tools Used: Wireshark, Zui, NetworkMiner, VirusTotal Summary: This lab involved investigating a PCAP from a compromised host. It began with a phishing email that contained a download link for a keylogger. The primary tools used were Wireshark and NetworkMiner, although, you could easily complete this challenge through using only Wireshark. I found this lab to be enjoyable, as it walks you through a lot of Wireshark features that can be super helpful when baselining network traffic. Scenario: An accountant at your organization received an email regarding an invoice with a download link. Suspicious network traffic was observed shortly after opening the email. As a SOC analyst, investigate the network trace and analyze exfiltration attempts. How many packets does the capture have? If you open the PCAP file w

## Concept

HawkEye Lab Platform: CyberDefenders Category: Network Forensics Difficulty: Medium Tools Used: Wireshark, Zui, NetworkMiner, VirusTotal Summary: This lab involved investigating a PCAP from a compromised host. It began with a phishing email that contained a download link for a keylogger. The primary tools used were Wireshark and NetworkMiner, although, you could easily complete this challenge through using only Wireshark. I found this lab to be enjoyable, as it walks you through a lot of Wireshark features that can be super helpful when baselining network traffic. Scenario: An accountant at your organization received an email regarding an invoice with a download link. Suspicious network traffic was observed shortly after opening the email. As a SOC analyst, investigate the network trace and analyze exfiltration attempts. How many packets does the capture have? If you open the PCAP file w

## Objective

Reproduce the documented solution for cyber defenders hawkeye lab and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Tools

file, wireshark, cyberchef

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

**Expected:** (ip.addr=={target_ip}) && (dhcp)

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

**Expected:** dns

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

**Expected:** _path=="dns"

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

**Expected:** dns

### exploitation: Documented command 5

Run the documented command 5 and inspect its output.

**Expected:** ip.addr=={target_ip}

### exploitation: Documented command 6

Run the documented command 6 and inspect its output.

**Expected:** ip.addr=={target_ip} && http

## Source

- Repository: `tim-barc/ctf_writeups`
- Path: `writeups/cyber_defenders_hawkeye_lab.pdf`
- Commit: `0dde10d9fa516621040828b60a2a91584ba07515`
- URL: https://github.com/tim-barc/ctf_writeups/blob/0dde10d9fa516621040828b60a2a91584ba07515/writeups/cyber_defenders_hawkeye_lab.pdf

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
