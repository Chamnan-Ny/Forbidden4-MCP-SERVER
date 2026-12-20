# cyber defenders jetbrains lab

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-F4A6D1377CEC2EE8`
> Repository: tim-barc/ctf_writeups
> Original path: writeups/cyber_defenders_jetbrains_lab.pdf
> Source: https://github.com/tim-barc/ctf_writeups/blob/0dde10d9fa516621040828b60a2a91584ba07515/writeups/cyber_defenders_jetbrains_lab.pdf
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `authentication_bypass`
**Platform:** Unknown
**Difficulty:** 

## Description

JetBrains Lab Platform: CyberDefenders Category: Network Forensics Difficulty: Easy Tools Used: Wireshark, Zui Summary: This lab involved investigating a TeamCity JetBrains web server vulnerable to CVE- 2024-27198 using a provided PCAP file, Wireshark, and Zui. Initial exploitation of the authentication bypass vulnerability was observed when the threat actor issued a GET request to to “/hax?jsp=/app/rest/server;.jsp”, a URI commonly referenced in reports and proof-of-concept exploits for CVE-2024-27198. Following successful exploitation, the threat actor created a user account named “c91oyemw” with system administrator privileges and subsequently uploaded a JSP webshell, which was used to executed multiple commands on the server. Scenario: During a recent security incident, an attacker successfully exploited a vulnerability in our web server, allowing them to upload webshells and gain fu

## Concept

JetBrains Lab Platform: CyberDefenders Category: Network Forensics Difficulty: Easy Tools Used: Wireshark, Zui Summary: This lab involved investigating a TeamCity JetBrains web server vulnerable to CVE- 2024-27198 using a provided PCAP file, Wireshark, and Zui. Initial exploitation of the authentication bypass vulnerability was observed when the threat actor issued a GET request to to “/hax?jsp=/app/rest/server;.jsp”, a URI commonly referenced in reports and proof-of-concept exploits for CVE-2024-27198. Following successful exploitation, the threat actor created a user account named “c91oyemw” with system administrator privileges and subsequently uploaded a JSP webshell, which was used to executed multiple commands on the server. Scenario: During a recent security incident, an attacker successfully exploited a vulnerability in our web server, allowing them to upload webshells and gain fu

## Objective

Reproduce the documented solution for cyber defenders jetbrains lab and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- TLDR:

## Tools

file, wireshark, docker

## Phases

### analysis: TLDR:

Research critical severity vulnerabilities associated with the server version identified in the previous question. After searching for “jetbrains version 2023.11.3 vulnerability”, we can find an authentication bypass vulnerability that was given a CVSS score of 9.8: Let’s now verify if this vulnerability was exploited. This report by Rapid7 covers this vulnerability in great detail. The following is a snippet from the report that will help us detect exploitation of this vulnerability: “To levera

**Expected:** o
...
o
...
o
...
ip.dst_host=={target_ip} && ip.src_host == {target_ip} &&
http.request.method==POST

## Source

- Repository: `tim-barc/ctf_writeups`
- Path: `writeups/cyber_defenders_jetbrains_lab.pdf`
- Commit: `0dde10d9fa516621040828b60a2a91584ba07515`
- URL: https://github.com/tim-barc/ctf_writeups/blob/0dde10d9fa516621040828b60a2a91584ba07515/writeups/cyber_defenders_jetbrains_lab.pdf

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
