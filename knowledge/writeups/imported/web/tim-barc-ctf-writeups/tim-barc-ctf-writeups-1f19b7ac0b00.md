# cyber defenders xxe infiltration lab

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-864F0AA2437CFD8F`
> Repository: tim-barc/ctf_writeups
> Original path: writeups/cyber_defenders_xxe_infiltration_lab.pdf
> Source: https://github.com/tim-barc/ctf_writeups/blob/0dde10d9fa516621040828b60a2a91584ba07515/writeups/cyber_defenders_xxe_infiltration_lab.pdf
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `file_upload`
**Platform:** Unknown
**Difficulty:** 

## Description

XXE Infiltration Lab Platform: CyberDefenders Category: Network Forensics Difficulty: Easy Tools Used: Wireshark, Zui Summary: This lab involved analysing a server compromised via an XML External Entity (XXE) vulnerability. The attack commenced with a SYN-ACK port scan that identified exposed services, including HTTP and MySQL. The threat actor then proceeded to exploit the XXE vulnerability by sending a malicious XML payload in a POST request to “upload.php”. Through this technique, the threat actor accessed sensitive files such as /etc/passwd and config.php, which contained MySQL database credentials. The XXE vulnerability was further used to drop a web shell (“booking.php”), which was used to execute multiple commands on the compromised server. Following this, the threat actor was observed accessing the MySQL Database using the harvested credentials. Scenario: An automated alert has d

## Concept

XXE Infiltration Lab Platform: CyberDefenders Category: Network Forensics Difficulty: Easy Tools Used: Wireshark, Zui Summary: This lab involved analysing a server compromised via an XML External Entity (XXE) vulnerability. The attack commenced with a SYN-ACK port scan that identified exposed services, including HTTP and MySQL. The threat actor then proceeded to exploit the XXE vulnerability by sending a malicious XML payload in a POST request to “upload.php”. Through this technique, the threat actor accessed sensitive files such as /etc/passwd and config.php, which contained MySQL database credentials. The XXE vulnerability was further used to drop a web shell (“booking.php”), which was used to execute multiple commands on the compromised server. Following this, the threat actor was observed accessing the MySQL Database using the harvested credentials. Scenario: An automated alert has d

## Objective

Reproduce the documented solution for cyber defenders xxe infiltration lab and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Tools

file, wireshark

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

**Expected:** tcp.flags.syn==1 && tcp.flags.ack==1

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

**Expected:** _path=="http" | cut ts, id.orig_h, id.resp_h, method, host, uri,
user_agent

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

**Expected:** _path=="http" | cut ts, id.orig_h, id.resp_h, method, host, uri,
user_agent | method=="POST"

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

**Expected:** http.request.method==POST

### exploitation: Documented command 5

Run the documented command 5 and inspect its output.

**Expected:** _path=="files" | mime_type=="application/xml" |
id.orig_h=={target_ip}

### exploitation: Documented command 6

Run the documented command 6 and inspect its output.

**Expected:** http.request.method==POST

## Source

- Repository: `tim-barc/ctf_writeups`
- Path: `writeups/cyber_defenders_xxe_infiltration_lab.pdf`
- Commit: `0dde10d9fa516621040828b60a2a91584ba07515`
- URL: https://github.com/tim-barc/ctf_writeups/blob/0dde10d9fa516621040828b60a2a91584ba07515/writeups/cyber_defenders_xxe_infiltration_lab.pdf

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
