# The Download 02 — Phishing Payload

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-36285041C710D84B`
> Repository: Nate-br/ethiopian-ctf-writeups
> Original path: BunaByte/EACAS/forensics/The Download 02.md
> Source: https://github.com/Nate-br/ethiopian-ctf-writeups/blob/d4d7fb1eb4726f6088db6b8db57db8802e6d1712/BunaByte/EACAS/forensics/The%20Download%2002.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `memory_forensics`
**Platform:** EACAS
**Difficulty:** 

## Description

After identifying the phishing email from Challenge 1, we know someone clicked the malicious link. Our network monitoring system was recording traffic on the compromised VLAN at the time. The packet capture shows the exact moment the admin's workstation reached out to the attacker's server and downloaded something. Find the name of the file that was downloaded. Files: network_capture.pcap (1,390 bytes, 11 packets)

## Concept

After identifying the phishing email from Challenge 1, we know someone clicked the malicious link. Our network monitoring system was recording traffic on the compromised VLAN at the time. The packet capture shows the exact moment the admin's workstation reached out to the attacker's server and downloaded something. Find the name of the file that was downloaded. Files: network_capture.pcap (1,390 bytes, 11 packets)

## Objective

Reproduce the documented solution for The Download 02 — Phishing Payload and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 2. Identify the Downloaded File
- Flag

## Tools

file

## Phases

### analysis: 2. Identify the Downloaded File

The HTTP response includes: The payload starts with MZ — a Windows executable stub, though only 66 bytes (likely a minimal downloader or launcher).

Documented artifact:
Content-Disposition: attachment; filename="billing_patch_v2.exe"
Content-Type: application/x-msdownload
Content-Length: 66

### flag_recovery: Flag

The attacker hosted a malicious executable on a domain impersonating a telecom update server, and the admin's workstation downloaded it via HTTP.

**Expected:** [REDACTED]

## Lessons Learned

- A small pcap can be fully reconstructed by following the packet timeline: DNS resolution → TCP handshake → HTTP GET → 200 response.
- The Content-Disposition header names the downloaded file; Content-Type and Content-Length confirm the executable delivery.
- The payload's MZ magic reveals a Windows executable — only 66 bytes, indicating a minimal downloader or launcher.
- An attacker-controlled domain (telecom-update-server.local) impersonating a legitimate update server is the campaign's delivery mechanism.

## Source

- Repository: `Nate-br/ethiopian-ctf-writeups`
- Path: `BunaByte/EACAS/forensics/The Download 02.md`
- Commit: `d4d7fb1eb4726f6088db6b8db57db8802e6d1712`
- URL: https://github.com/Nate-br/ethiopian-ctf-writeups/blob/d4d7fb1eb4726f6088db6b8db57db8802e6d1712/BunaByte/EACAS/forensics/The%20Download%2002.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
