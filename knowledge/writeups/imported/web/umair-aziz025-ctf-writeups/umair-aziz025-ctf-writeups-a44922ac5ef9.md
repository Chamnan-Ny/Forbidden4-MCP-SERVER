# Exploitation - KnightCTF 2026

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-77362240393D30EF`
> Repository: umair-aziz025/CTF_WRITEUPS
> Original path: KnightCTF 2026/writeups/FORENSICS_Exploitation.md
> Source: https://github.com/umair-aziz025/CTF_WRITEUPS/blob/6146a7dc24011d0b95b3d937eafbe2cd343c24d8/KnightCTF%202026/writeups/FORENSICS_Exploitation.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** KnightCTF 2026
**Difficulty:** 

## Description

The attacker appears to have identified a web application running on our server. We need to determine what application was being targeted. Find the version and username associated with the application in the capture. Flag Format: <REDACTED_FLAG>

## Concept

Downloaded pcap2.pcapng and analyzed HTTP traffic using tshark.

## Objective

Reproduce the documented solution for Exploitation - KnightCTF 2026 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Step 2: Identify the Web Application
- Step 3: Extract WordPress Version
- Step 3: Extract WordPress Version (command 2)
- Step 4: Find Username

## Tools

strings, tshark

## Phases

### analysis: Step 2: Identify the Web Application

Found WordPress installation at /wordpress/ on {target_ip}:

**Expected:** GET /wordpress/ HTTP/1.1
GET /wordpress/wp-login.php HTTP/1.1

### exfiltration: Step 3: Extract WordPress Version

Found version in the RSS/Atom feed generator tag: Output: Version: 6.9

```bash
strings pcap2.pcapng | grep "version=" | head -10
```

**Expected:** Output: Version: 6.

### exfiltration: Step 3: Extract WordPress Version (command 2)

Found version in the RSS/Atom feed generator tag: Output: Version: 6.9

Documented artifact:
WordPress

**Expected:** Output: Version: 6.

### analysis: Step 4: Find Username

Extracted HTTP POST data from login attempts: Decoded the hex POST data: Also confirmed via wp-json API response: Username: kadmin_user

```bash
tshark -r pcap2.pcapng -Y 'http.request.method == POST' -T fields -e http.file_data
```

**Expected:** [{"id":1,"name":"kadmin_user","url":"http://{target_ip}/wordpress",...}]

### analysis: Step 4: Find Username (command 2)

Extracted HTTP POST data from login attempts: Decoded the hex POST data: Also confirmed via wp-json API response: Username: kadmin_user

Documented artifact:
log=kadmin_user&pwd=<REDACTED_SECRET>

**Expected:** [{"id":1,"name":"kadmin_user","url":"http://{target_ip}/wordpress",...}]

### flag_recovery: Flag

Author: MR. Umair Date: January 20, 2026 Competition: KnightCTF 2026

Documented artifact:
<REDACTED_FLAG>

## Source

- Repository: `umair-aziz025/CTF_WRITEUPS`
- Path: `KnightCTF 2026/writeups/FORENSICS_Exploitation.md`
- Commit: `6146a7dc24011d0b95b3d937eafbe2cd343c24d8`
- URL: https://github.com/umair-aziz025/CTF_WRITEUPS/blob/6146a7dc24011d0b95b3d937eafbe2cd343c24d8/KnightCTF%202026/writeups/FORENSICS_Exploitation.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
