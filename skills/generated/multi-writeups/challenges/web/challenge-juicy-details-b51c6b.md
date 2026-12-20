---
id: challenge-juicy-details-b51c6b
name: Juicy Details
description: Most answers live in access.log. Filter by User-Agent strings — automated tools leave distinctive signatures at the end of each line.
category: web
triggers: [juicy details, sql_injection, tryhackme, juicy, details]
tools: [nmap, feroxbuster, sqlmap, curl, strings, file, hydra]
artifacts: [.log, .zip]
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: elyasuuuuu-write-up-ff8e9581b4e8
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Juicy Details

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `elyasuuuuu-write-up-ff8e9581b4e8.json` (`TECH-9A4186F5A15616C4`)
**Source validation:** `imported`

## When to use

- Juicy Details
- sql_injection
- TryHackMe

## Steps

### 1. Introduction — Are you ready?

You were hired as an analyst for a major juice shop chain. An attacker breached the network. Your job: 1. Identify techniques and tools used 2. Find vulnerable endpoints 3. Determine what sensitive data was stolen Download logs.zip from the room, extract it, then type I am ready! on TryHackMe to begin. Three log files matter:

```bash
unzip logs.zip
cd logs/
```

### 2. Identify attacker tools (in order of appearance)

Legitimate browser traffic (Firefox, Chrome) should be excluded. Tool markers appear in User-Agent headers: Or search each tool explicitly and note chronological order in the log: Typical markers: (Nmap), (Hydra), (http://sqlmap.org), curl/, feroxbuster. Order: scanning → brute-force → SQLi → manual HTTP → directory enumeration.

```bash
grep -v Firefox access.log | grep -v Chrome | less
```

### 3. Identify attacker tools (in order of appearance) (command 2)

Legitimate browser traffic (Firefox, Chrome) should be excluded. Tool markers appear in User-Agent headers: Or search each tool explicitly and note chronological order in the log: Typical markers: (Nmap), (Hydra), (http://sqlmap.org), curl/, feroxbuster. Order: scanning → brute-force → SQLi → manual HTTP → directory enumeration.

```bash
grep -i nmap access.log | head -1
grep -i hydra access.log | head -1
grep -i sqlmap access.log | head -1
grep -i curl access.log | head -1
grep -i feroxbuster access.log | head -1
```

### 4. Brute-force endpoint

Hydra targets login forms. Find all Hydra requests and note the URI: Look for POST requests to the login API path.

```bash
grep -i hydra access.log | head -5
```

### 5. SQL injection endpoint and parameter

sqlmap entries reveal both the vulnerable route and query parameter: The request URL follows the pattern /rest/products/search?q=... — the injectable parameter is visible in the query string.

```bash
grep -i sqlmap access.log | head -3
```

**Expected:** reveal both the vulnerable route and query parameter: The request URL follows the pattern /rest/products/search?q=.

### 6. File retrieval endpoint

After exploitation, the attacker enumerates directories with feroxbuster looking for file download paths: FTP-related paths appear late in the attack timeline. Cross-reference with vsftpd.log for confirmation.

```bash
grep -i feroxbuster access.log | tail -20
```

### 7. Email scraping — website section

Search for repeated GET requests that could expose user emails: Juice Shop exposes reviewer data via product review API routes (/rest/products//reviews). The room asks for the section name, not the URL path.

```bash
grep -i reviews access.log | head -10
```

### 8. Brute-force success and timestamp

Hydra runs with multiple threads (default 16). A successful login returns HTTP 200 instead of 401: The timestamp is in Apache combined log format: [11/Apr/2021:09:xx:xx +0000]. Answer format: Yay, or Nay if no 200 found.

```bash
grep -i hydra access.log | grep " 200 "
```

**Expected:** returns HTTP 200 instead of 401: The timestamp is in Apache combined log format: [11/Apr/2021:09:xx:xx +0000].

### 9. SQL injection — exfiltrated user fields

Inspect sqlmap UNION SELECT payloads and successful (200) responses: The attacker dumps columns from the Users table — identify which user information fields were retrieved (exclude internal IDs).

```bash
grep -i sqlmap access.log | grep -i union | tail -5
grep -i select access.log | grep " 200 " | tail -5
```

### 10. Files downloaded via FTP

Switch to vsftpd.log: Two backup files were retrieved. List both filenames (comma-separated, order as in logs).

```bash
grep -i download vsftpd.log
```

### 11. FTP service and account

From the same FTP log, identify: Which service was used (protocol name) Which account authenticated (anonymous FTP is common on misconfigured servers)

```bash
grep -i "anonymous\|login" vsftpd.log
```

### 12. Shell access — service and username

Check auth.log for successful remote login: Look for Accepted password for from ... ssh2.

```bash
grep -i accepted auth.log
```

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
