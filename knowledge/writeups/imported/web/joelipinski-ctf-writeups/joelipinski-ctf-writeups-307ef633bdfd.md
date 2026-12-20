# Load a capture in Wireshark from the command line

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-11BFD0557D0A316D`
> Repository: JoeLipinski/CTF-Writeups
> Original path: markdown/Cyber Quest/Spring 2026.md
> Source: https://github.com/JoeLipinski/CTF-Writeups/blob/5252d88d73c4d69499573bae113eeee6ccca2699/markdown/Cyber%20Quest/Spring%202026.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

Objective: Analyze six packet captures to reconstruct the full attack chain against an internet-exposed SCADA test environment — from initial entry through internal reconnaissance, protocol analysis, web interface probing, and a Man-in-the-Middle attack. Description: A small utility's SCADA test environment was connected to the internet via a DSL line without adequate security. After the lead engineer observed odd behavior, six packet captures were collected for forensic analysis. This write-up walks through all 29 challenge questions, demonstrating how to use Wireshark to answer each one and reproduce the findings.

## Concept

Objective: Analyze six packet captures to reconstruct the full attack chain against an internet-exposed SCADA test environment — from initial entry through internal reconnaissance, protocol analysis, web interface probing, and a Man-in-the-Middle attack. Description: A small utility's SCADA test environment was connected to the internet via a DSL line without adequate security. After the lead engineer observed odd behavior, six packet captures were collected for forensic analysis. This write-up walks through all 29 challenge questions, demonstrating how to use Wireshark to answer each one and reproduce the findings.

## Objective

Reproduce the documented solution for Load a capture in Wireshark from the command line and recover the flag.

## Prerequisites

- Operating System: Kali Linux / any OS with Wireshark Tools Used: #Wireshark Artifact Files: Key Hosts:

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Steps to Reproduce
- Steps to Reproduce (command 2)

## Tools

netcat, python, file, wireshark

## Phases

### analysis: Steps to Reproduce

In hmi_web_recon.pcap, filter for HTTP requests: Select any request and expand Hypertext Transfer Protocol in the Packet Details pane: This is Safari 5.1.2 on a Mac — the attacker's real machine, not the Linux pivot host.

**Expected:** http.request
...
User-Agent: Mozilla/5.0 (Macintosh; Intel Mac OS X 10_6_8) AppleWebKit/534.52.7
(KHTML, like Gecko) Version/5.1.2 Safari/534.52.7

### analysis: Steps to Reproduce

Three pieces of evidence in hmi_web_recon.pcap tell this story together: 1. Source IP is the Linux pivot host: 2. User-Agent shows a Mac: 3. Host header reveals localhost tunneling: In the HTTP request headers: What happened: The attacker ran SSH local port forwarding on their Mac: This command forwards localhost:8080 on their Mac through the SSH tunnel to {target_ip}:80. They then browsed http://127.0.0.1:8080 with Safari. Traffic exits from {target_ip} as if the pivot host made the requests, but

Documented artifact:
ip.src == {target_ip}

**Expected:** User-Agent: Mozilla/5.0 (Macintosh; Intel Mac OS X 10_6_8) ... Safari/534.52.7
...
Host: 127.0.0.1:8080

### analysis: Steps to Reproduce (command 2)

Three pieces of evidence in hmi_web_recon.pcap tell this story together: 1. Source IP is the Linux pivot host: 2. User-Agent shows a Mac: 3. Host header reveals localhost tunneling: In the HTTP request headers: What happened: The attacker ran SSH local port forwarding on their Mac: This command forwards localhost:8080 on their Mac through the SSH tunnel to {target_ip}:80. They then browsed http://127.0.0.1:8080 with Safari. Traffic exits from {target_ip} as if the pivot host made the requests, but

```bash
ssh -L 8080:{target_ip}:80 user@
```

**Expected:** User-Agent: Mozilla/5.0 (Macintosh; Intel Mac OS X 10_6_8) ... Safari/534.52.7
...
Host: 127.0.0.1:8080

### analysis: Steps to Reproduce

In hmi_web_recon.pcap, filter for the Digest authentication exchange: Expand the Authorization header on frame 14 to get the Digest parameters: Digest authentication hashes the password — it is never sent in cleartext. To verify which password was used, compute the expected Digest response for each candidate using the RFC 2617 formula: The matching password is L3tmein — a weak, predictable password for a critical infrastructure system. [!tip] Tip You can reproduce this offline with Python: impor

Documented artifact:
username="fmeyer"
realm="PeakHMI"
nonce=""
nc=
cnonce=
response="e84d8e1c7e3506b2d9ebdbe42068919d"

**Expected:** http.authorization

### analysis: Steps to Reproduce (command 2)

In hmi_web_recon.pcap, filter for the Digest authentication exchange: Expand the Authorization header on frame 14 to get the Digest parameters: Digest authentication hashes the password — it is never sent in cleartext. To verify which password was used, compute the expected Digest response for each candidate using the RFC 2617 formula: The matching password is L3tmein — a weak, predictable password for a critical infrastructure system. [!tip] Tip You can reproduce this offline with Python: impor

Documented artifact:
HA1      = MD5(username:realm:password)
         = MD5(fmeyer:PeakHMI:)

HA2      = MD5(method:uri)
         = MD5(GET:/)

response = MD5(HA1:nonce:nc:cnonce:qop:HA2)

**Expected:** http.authorization

## Source

- Repository: `JoeLipinski/CTF-Writeups`
- Path: `markdown/Cyber Quest/Spring 2026.md`
- Commit: `5252d88d73c4d69499573bae113eeee6ccca2699`
- URL: https://github.com/JoeLipinski/CTF-Writeups/blob/5252d88d73c4d69499573bae113eeee6ccca2699/markdown/Cyber%20Quest/Spring%202026.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
