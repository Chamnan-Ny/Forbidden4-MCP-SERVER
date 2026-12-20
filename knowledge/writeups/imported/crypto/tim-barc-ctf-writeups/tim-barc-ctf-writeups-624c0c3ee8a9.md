# cyber defenders rceminer lab

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-11635678F9F42B5A`
> Repository: tim-barc/ctf_writeups
> Original path: writeups/cyber_defenders_rceminer_lab.pdf
> Source: https://github.com/tim-barc/ctf_writeups/blob/0dde10d9fa516621040828b60a2a91584ba07515/writeups/cyber_defenders_rceminer_lab.pdf
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

RCEMiner Lab Platform: CyberDefenders Category: Network Forensics Difficulty: Medium Tools Used: Wireshark, VirusTotal Summary: This lab involved investigating a pcap from a vulnerable web server using Wireshark. The web server in question was vulnerable to CVE-2024-4577, an RCE vulnerability that led to XMRig crypto mining software being installed on the server. I found this lab to be enjoyable and challenging; it tests your ability to baseline network traffic and hunt for anomalies. It covers everything from initial access to impact, including execution, command and control, exfiltration, and more. I highly recommend completing this lab if you plan on improving your network forensics skills. Scenario: Over the past 24 hours, the IT department has noticed a drastic increase in CPU and memory usage on several publicly accessible servers. Initial assessments indicate that the spike may be

## Concept

RCEMiner Lab Platform: CyberDefenders Category: Network Forensics Difficulty: Medium Tools Used: Wireshark, VirusTotal Summary: This lab involved investigating a pcap from a vulnerable web server using Wireshark. The web server in question was vulnerable to CVE-2024-4577, an RCE vulnerability that led to XMRig crypto mining software being installed on the server. I found this lab to be enjoyable and challenging; it tests your ability to baseline network traffic and hunt for anomalies. It covers everything from initial access to impact, including execution, command and control, exfiltration, and more. I highly recommend completing this lab if you plan on improving your network forensics skills. Scenario: Over the past 24 hours, the IT department has noticed a drastic increase in CPU and memory usage on several publicly accessible servers. Initial assessments indicate that the spike may be

## Objective

Reproduce the documented solution for cyber defenders rceminer lab and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- TLDR:
- TDLR:

## Tools

strings, file, wireshark, cyberchef

## Phases

### analysis: TLDR:

Research the version of the web server and focus on RCE vulnerabilities. When approaching network forensics, I like to begin by baselining the traffic, which involves understanding what sort of traffic is within the PCAP (i.e., protocols, hosts, volume, etc). Wireshark provides great functionality to do so through its Statistics tab. Let’s start by navigating to Statistics > Protocol Hierarchy to get an idea of the sort of traffic contained within the PCAP: As you can see in the above image a co

**Expected:** http && ip.src == {target_ip}
...
ip.src == {target_ip} && http
...
ip.dst == {target_ip} && http && http.request.uri contains "%AD"

### analysis: TDLR:

Keyword search for common crypto mining software, alternatively, you can investigate hosts to which the web server has communicated with frequently (Statistics > Conversations > IPv4, filter the packet count column in descending order). A popular crypto mining tool used by threat actors is called XMRig, we can leverage this by searching for packets that contain the string “xmrig” and explore them further: • If you follow the TCP stream for the first packet (or any for that matter), we can see in

**Expected:** frame matches "xmrig"

## Source

- Repository: `tim-barc/ctf_writeups`
- Path: `writeups/cyber_defenders_rceminer_lab.pdf`
- Commit: `0dde10d9fa516621040828b60a2a91584ba07515`
- URL: https://github.com/tim-barc/ctf_writeups/blob/0dde10d9fa516621040828b60a2a91584ba07515/writeups/cyber_defenders_rceminer_lab.pdf

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
