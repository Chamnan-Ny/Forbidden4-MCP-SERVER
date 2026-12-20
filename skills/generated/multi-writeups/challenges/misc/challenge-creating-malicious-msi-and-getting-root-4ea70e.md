---
id: challenge-creating-malicious-msi-and-getting-root-4ea70e
name: Creating Malicious MSI and Getting Root
description: Learn AWS hacking from zero to hero with htARTE (HackTricks AWS Red Team Expert)! Other ways to support HackTricks: If you want to see your company advertised in HackTricks or download HackTricks in PDF Check the SUBSCRIPTION PLANS! Get the official PEASS & HackTricks swag Discover The PEASS Family, our collection of exclusive NFTs Join the 💬 Discord group or the telegram group or follow us on Twitter 🐦 @carlospolopm. Share your hacking tricks by submitting PRs to the HackTricks and HackTricks Cloud github repos.
category: misc
triggers: [creating malicious msi and getting root, general, unknown, creating, malicious, msi, getting, root]
tools: [file]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: shishirsub10-hacktricks-559c50ab1e70
source_type: challenge
version: 1.0.0
level: technique
depends_on: [misc-category-overview]
references: [skill:misc-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Creating Malicious MSI and Getting Root

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `shishirsub10-hacktricks-559c50ab1e70.json` (`TECH-70363F02FA565F13`)
**Source validation:** `imported`

## When to use

- Creating Malicious MSI and Getting Root
- general
- Unknown

## Steps

### 1. Documented command 1

Run the documented command 1 and inspect its output. Documented artifact: cmd.exe /C "c:\users\public\desktop\shortcuts\rick.lnk" fail_here </InstallExecuteSequenc

### 2. Documented command 2

Run the documented command 2 and inspect its output.

**Expected:** candle.exe -out C:\tem\wix C:\tmp\Ethereal\msi.xml

### 3. Documented command 3

Run the documented command 3 and inspect its output.

**Expected:** light.exe -out C:\tm\Ethereal\rick.msi C:\tmp\wix

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
