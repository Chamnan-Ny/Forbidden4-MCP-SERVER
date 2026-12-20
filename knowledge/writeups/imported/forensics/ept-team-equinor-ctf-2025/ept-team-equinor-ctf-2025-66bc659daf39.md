# bwnfools

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-F7BD780196AA0E31`
> Repository: ept-team/equinor-ctf-2025
> Original path: writeups/forensics/Insider Threat/bwnfools/README.md
> Source: https://github.com/ept-team/equinor-ctf-2025/blob/98ff144e0fb6b99be4d85ddb6eaa17aa6a81568d/writeups/forensics/Insider%20Threat/bwnfools/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `network_forensics`
**Platform:** Equinor CTF 2025
**Difficulty:** 

## Description

Opening the provided PCAP file, I started browsing through the captured traffic. Near the end, a TCP stream caught my eye. It looked like an email conversation. One of the messages referenced an earlier email with _“attached instructions.”_ I scrolled up and found the original email that included a ZIP file said to be _“encrypted with your regular account password.”_ This looked promising. The PCAP captured the full POP3 session, including the users login. The attachment was base64 encoded. I copied the block into CyberChef, ran the From Base64 recipe, and it produced a ZIP file. Saving it as upload_info.zip and trying to extract it prompted for a password: The email had already told us the

## Concept

Opening the provided PCAP file, I started browsing through the captured traffic. Near the end, a TCP stream caught my eye. It looked like an email conversation. One of the messages referenced an earlier email with _“attached instructions.”_ I scrolled up and found the original email that included a ZIP file said to be _“encrypted with your regular account password.”_ This looked promising. The PCAP captured the full POP3 session, including the users login. The attachment was base64 encoded. I copied the block into CyberChef, ran the From Base64 recipe, and it produced a ZIP file. Saving it as upload_info.zip and trying to extract it prompted for a password: The email had already told us the

## Objective

Reproduce the documented solution for bwnfools and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution
- Solution (command 2)

## Tools

file, cyberchef

## Phases

### exploitation: Solution

Opening the provided PCAP file, I started browsing through the captured traffic. Near the end, a TCP stream caught my eye. It looked like an email conversation. One of the messages referenced an earlier email with _“attached instructions.”_ I scrolled up and found the original email that included a ZIP file said to be _“encrypted with your regular account password.”_ This looked promising. The PCAP captured the full POP3 session, including the users login. The attachment was base64 encoded. I co

Documented artifact:
+OK Dovecot (Ubuntu) ready.

CAPA

+OK
CAPA
TOP
UIDL
RESP-CODES
PIPELINING
AUTH-RESP-CODE
USER
SASL PLAIN
.

AUTH PLAIN

+ 

AGpyZWVkAGlsb3ZlamFzb242

+OK Logged in.

STAT

+OK 3 4695

LIST

+OK 3 messages:
1 795
2 1378
3 2522
.

UIDL

+OK
1 0000000e68207d26
2 0000000f68207d26
3 0000001068207d26
.

RETR 3

+OK 2522 octets
Return-Path: 
X-Original-To: jreed@veltrixdynamics.com
Delivered-To: jreed@veltrixdynamics.com
Received: from [{target_ip}] (unknown [{target_ip}])
	by ubuntu.localdomain (Postfix) with ESMTP id 33132E17C6
	for ; Sun, 11 May 2025 14:23:00 +0200 (CEST)
Content-Type: multipart/mixed; boundary="------------x0Wn0IJg8y05ydsGoLAn7bnc"
Message-ID: 
Date: Sun, 11 May 2025 14:23:00 +0200
MIME-Version: 1.0
User-Agent: Mozilla Thunderbird
Subject: Re: Checking in
From: bitsh4dow 
To: Jason Reed 
References: 
 
 
Content-Language: en-US
In-Reply-To: <71eb8933-41f9-40bb-b14d-8

### exploitation: Solution (command 2)

Opening the provided PCAP file, I started browsing through the captured traffic. Near the end, a TCP stream caught my eye. It looked like an email conversation. One of the messages referenced an earlier email with _“attached instructions.”_ I scrolled up and found the original email that included a ZIP file said to be _“encrypted with your regular account password.”_ This looked promising. The PCAP captured the full POP3 session, including the users login. The attachment was base64 encoded. I co

```bash
unzip upload_info.zip
Archive:  upload_info.zip
[upload_info.zip] upload_info.txt password:
```

## Source

- Repository: `ept-team/equinor-ctf-2025`
- Path: `writeups/forensics/Insider Threat/bwnfools/README.md`
- Commit: `98ff144e0fb6b99be4d85ddb6eaa17aa6a81568d`
- URL: https://github.com/ept-team/equinor-ctf-2025/blob/98ff144e0fb6b99be4d85ddb6eaa17aa6a81568d/writeups/forensics/Insider%20Threat/bwnfools/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
