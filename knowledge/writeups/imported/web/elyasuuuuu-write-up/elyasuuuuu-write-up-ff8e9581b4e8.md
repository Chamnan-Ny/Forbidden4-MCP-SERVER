# Juicy Details

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-9A4186F5A15616C4`
> Repository: Elyasuuuuu/write-up
> Original path: TryHackMe/juicy-details.md
> Source: https://github.com/Elyasuuuuu/write-up/blob/601933df3314a85d7fd873102befe0d8d300a458/TryHackMe/juicy-details.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `sql_injection`
**Platform:** TryHackMe
**Difficulty:** 

## Description

Most answers live in access.log. Filter by User-Agent strings — automated tools leave distinctive signatures at the end of each line.

## Concept

Most answers live in access.log. Filter by User-Agent strings — automated tools leave distinctive signatures at the end of each line.

## Objective

Reproduce the documented solution for Juicy Details and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Introduction — Are you ready?
- Identify attacker tools (in order of appearance)
- Identify attacker tools (in order of appearance) (command 2)
- Brute-force endpoint

## Tools

nmap, feroxbuster, sqlmap, curl, strings, file, hydra

## Phases

### analysis: Introduction — Are you ready?

You were hired as an analyst for a major juice shop chain. An attacker breached the network. Your job: 1. Identify techniques and tools used 2. Find vulnerable endpoints 3. Determine what sensitive data was stolen Download logs.zip from the room, extract it, then type I am ready! on TryHackMe to begin. Three log files matter:

```bash
unzip logs.zip
cd logs/
```

### exploitation: Identify attacker tools (in order of appearance)

Legitimate browser traffic (Firefox, Chrome) should be excluded. Tool markers appear in User-Agent headers: Or search each tool explicitly and note chronological order in the log: Typical markers: (Nmap), (Hydra), (http://sqlmap.org), curl/, feroxbuster. Order: scanning → brute-force → SQLi → manual HTTP → directory enumeration.

```bash
grep -v Firefox access.log | grep -v Chrome | less
```

### exploitation: Identify attacker tools (in order of appearance) (command 2)

Legitimate browser traffic (Firefox, Chrome) should be excluded. Tool markers appear in User-Agent headers: Or search each tool explicitly and note chronological order in the log: Typical markers: (Nmap), (Hydra), (http://sqlmap.org), curl/, feroxbuster. Order: scanning → brute-force → SQLi → manual HTTP → directory enumeration.

```bash
grep -i nmap access.log | head -1
grep -i hydra access.log | head -1
grep -i sqlmap access.log | head -1
grep -i curl access.log | head -1
grep -i feroxbuster access.log | head -1
```

### exploitation: Brute-force endpoint

Hydra targets login forms. Find all Hydra requests and note the URI: Look for POST requests to the login API path.

```bash
grep -i hydra access.log | head -5
```

### exploitation: SQL injection endpoint and parameter

sqlmap entries reveal both the vulnerable route and query parameter: The request URL follows the pattern /rest/products/search?q=... — the injectable parameter is visible in the query string.

```bash
grep -i sqlmap access.log | head -3
```

**Expected:** reveal both the vulnerable route and query parameter: The request URL follows the pattern /rest/products/search?q=.

### analysis: File retrieval endpoint

After exploitation, the attacker enumerates directories with feroxbuster looking for file download paths: FTP-related paths appear late in the attack timeline. Cross-reference with vsftpd.log for confirmation.

```bash
grep -i feroxbuster access.log | tail -20
```

### analysis: Email scraping — website section

Search for repeated GET requests that could expose user emails: Juice Shop exposes reviewer data via product review API routes (/rest/products//reviews). The room asks for the section name, not the URL path.

```bash
grep -i reviews access.log | head -10
```

### exploitation: Brute-force success and timestamp

Hydra runs with multiple threads (default 16). A successful login returns HTTP 200 instead of 401: The timestamp is in Apache combined log format: [11/Apr/2021:09:xx:xx +0000]. Answer format: Yay, or Nay if no 200 found.

```bash
grep -i hydra access.log | grep " 200 "
```

**Expected:** returns HTTP 200 instead of 401: The timestamp is in Apache combined log format: [11/Apr/2021:09:xx:xx +0000].

### exploitation: SQL injection — exfiltrated user fields

Inspect sqlmap UNION SELECT payloads and successful (200) responses: The attacker dumps columns from the Users table — identify which user information fields were retrieved (exclude internal IDs).

```bash
grep -i sqlmap access.log | grep -i union | tail -5
grep -i select access.log | grep " 200 " | tail -5
```

### analysis: Files downloaded via FTP

Switch to vsftpd.log: Two backup files were retrieved. List both filenames (comma-separated, order as in logs).

```bash
grep -i download vsftpd.log
```

### analysis: FTP service and account

From the same FTP log, identify: Which service was used (protocol name) Which account authenticated (anonymous FTP is common on misconfigured servers)

```bash
grep -i "anonymous\|login" vsftpd.log
```

### exploitation: Shell access — service and username

Check auth.log for successful remote login: Look for Accepted password for from ... ssh2.

```bash
grep -i accepted auth.log
```

## Lessons Learned

- Juice Shop is a deliberately vulnerable app — this room shows how a real breach looks in plain-text logs, and why centralized logging matters.

## Source

- Repository: `Elyasuuuuu/write-up`
- Path: `TryHackMe/juicy-details.md`
- Commit: `601933df3314a85d7fd873102befe0d8d300a458`
- URL: https://github.com/Elyasuuuuu/write-up/blob/601933df3314a85d7fd873102befe0d8d300a458/TryHackMe/juicy-details.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
