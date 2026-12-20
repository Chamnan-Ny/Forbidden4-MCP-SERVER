---
id: challenge-lfi2rce-via-temp-file-uploads-9f9746
name: lfi2rce via temp file uploads
description: Learn AWS hacking from zero to hero with htARTE (HackTricks AWS Red Team Expert)! Other ways to support HackTricks: If you want to see your company advertised in HackTricks or download HackTricks in PDF Check the SUBSCRIPTION PLANS! Get the official PEASS & HackTricks swag Discover The PEASS Family, our collection of exclusive NFTs Join the 💬 Discord group or the telegram group or follow us on Twitter 🐦 @carlospolopm. Share your hacking tricks by submitting PRs to the HackTricks and HackTricks Cloud github repos. Check the full details of this technique in https://gynvael.coldwind.pl/download.
category: web
triggers: [lfi2rce via temp file uploads, lfi, unknown, lfi2rce, temp, file, uploads]
tools: [file]
artifacts: [.pdf]
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: shishirsub10-hacktricks-7817a8901b06
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# lfi2rce via temp file uploads

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `shishirsub10-hacktricks-7817a8901b06.json` (`TECH-23EE63522CD8994E`)
**Source validation:** `imported`

## When to use

- lfi2rce via temp file uploads
- lfi
- Unknown

## Steps

### 1. Exploitation on Windows Systems

On Windows, PHP generates temporary file names using the GetTempFileName function, resulting in a pattern like \.TMP. Notably: The default path is typically C:\Windows\Temp. The prefix is usually "php". The represents a unique hexadecimal value. Crucially, due to the function's limitation, only the lower 16 bits are used, allowing for a maximum of 65,535 unique names with constant path and prefix, making brute force feasible. Moreover, the exploitation process is simplified on Windows systems. A Documented artifact: http://site/vuln.php?inc=c:\windows\temp\php<<

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
