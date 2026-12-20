---
id: challenge-sweettooth-dd25cd
name: Sweettooth
description: Public write-up for Sweettooth.
category: web
triggers: [sweettooth, authentication_bypass, unknown]
tools: [nmap, curl, wget, netcat, socat, python, file, docker]
artifacts: [.txt]
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: slowdeb-tryhackme-4acab3183fe3
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Sweettooth

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `slowdeb-tryhackme-4acab3183fe3.json` (`TECH-372C832B51AC16FE`)
**Source validation:** `imported`

## When to use

- Sweettooth
- authentication_bypass
- Unknown

## Steps

### 1. Documented command 1

Run the documented command 1 and inspect its output.

```bash
nmap -sV -sC -p- sweettooth.thm -oN nmap.txt

-sV → Probe open ports to determine service
-sC → Scan using the default set of scripts
-p- → Scan all ports
-oN → Save the ouput of the scan in a file
```

### 2. Documented command 2

Run the documented command 2 and inspect its output.

```bash
curl http://influxDb:8086/debug/requests
```

### 3. Documented command 3

Run the documented command 3 and inspect its output. Documented artifact: Type database name to access it, example: tanks To exit that database just write “exit” To display the contents of the database : SHOW measurements To select any columns from tables or database: SELECT * FROM (database/table)

### 4. Documented command 4

Run the documented command 4 and inspect its output.

**Expected:** SHOW measurements SELECT * FROM water_tank

### 5. Documented command 5

Run the documented command 5 and inspect its output.

**Expected:** Type "mixer" to select database SELECT * FROM mixer_stats

### 6. Documented command 6

Run the documented command 6 and inspect its output.

**Expected:** SELECT * FROM ssh

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
