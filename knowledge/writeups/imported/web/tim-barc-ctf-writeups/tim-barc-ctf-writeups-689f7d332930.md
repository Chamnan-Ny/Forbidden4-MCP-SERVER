# cyber defenders trident lab

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-B9126D4FB5C17A91`
> Repository: tim-barc/ctf_writeups
> Original path: writeups/cyber_defenders_trident_lab.pdf
> Source: https://github.com/tim-barc/ctf_writeups/blob/0dde10d9fa516621040828b60a2a91584ba07515/writeups/cyber_defenders_trident_lab.pdf
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `path_traversal`
**Platform:** Unknown
**Difficulty:** 

## Description

Trident Lab Platform: CyberDefenders Category: Network Forensics Difficulty: Medium Tools Used: Wireshark, NetworkMiner, Zui, IDA Pro, scdbg, VirusTotal Summary: This lab focuses on investigating a phishing email that compromised a host through a malicious Word document that exploits CVE-2021-40444. The document initiated the download of additional payloads, one of which unpacked a DLL that spawned a rundll32.exe process. This process was subsequently injected with shellcode that loaded wininet.dll and established a reverse shell connection to the threat actor over port 443. You are given a PCAP to investigate using various tools to trace the attack chain. I found this lab really engaging, for the reverse engineering component I referenced the official write-up which I also recommend you do as well. Scenario: As a soc analyst, a phishing attack attributed to a popular APT group targeted

## Concept

Trident Lab Platform: CyberDefenders Category: Network Forensics Difficulty: Medium Tools Used: Wireshark, NetworkMiner, Zui, IDA Pro, scdbg, VirusTotal Summary: This lab focuses on investigating a phishing email that compromised a host through a malicious Word document that exploits CVE-2021-40444. The document initiated the download of additional payloads, one of which unpacked a DLL that spawned a rundll32.exe process. This process was subsequently injected with shellcode that loaded wininet.dll and established a reverse shell connection to the threat actor over port 443. You are given a PCAP to investigate using various tools to trace the attack chain. I found this lab really engaging, for the reverse engineering component I referenced the official write-up which I also recommend you do as well. Scenario: As a soc analyst, a phishing attack attributed to a popular APT group targeted

## Objective

Reproduce the documented solution for cyber defenders trident lab and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- TLDR:

## Tools

strings, file, wireshark, ida

## Phases

### analysis: TLDR:

Filter for requests made by the victim and focus on User-Agent strings. We know that the “web server.docx” file we discovered earlier reaches out to “http://{target_ip}/word.html”, therefore, we can filter for GET requests made by our victim host and look for traffic to this IP: • Here we can find multiple requests for word.html: If you view the User-Agent string, we can see the version of Word running on the victim host: Alternatively, and my preferred approach, we can use the following Zui

**Expected:** ip.src=={target_ip} && ip.dst=={target_ip} && http
...
_path=="http" | count() by user_agent | sort -r count

## Source

- Repository: `tim-barc/ctf_writeups`
- Path: `writeups/cyber_defenders_trident_lab.pdf`
- Commit: `0dde10d9fa516621040828b60a2a91584ba07515`
- URL: https://github.com/tim-barc/ctf_writeups/blob/0dde10d9fa516621040828b60a2a91584ba07515/writeups/cyber_defenders_trident_lab.pdf

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
