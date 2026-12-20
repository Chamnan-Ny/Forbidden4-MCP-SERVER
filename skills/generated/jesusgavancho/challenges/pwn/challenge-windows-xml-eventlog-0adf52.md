---
id: challenge-windows-xml-eventlog-0adf52
name: windows xml eventLog
description: We can parse .evtx file in Linux using evtx_dump. Now we can find sensitive information from the parsed text.
category: pwn
triggers: [windows xml eventlog, general, unknown, windows, xml, eventlog]
tools: [wget, file, git]
artifacts: [.txt, .yml]
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: jesusgavancho-exploit-notes-81f2ceff61c3
source_type: challenge
version: 1.0.0
level: technique
depends_on: [pwn-category-overview]
references: [skill:pwn-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# windows xml eventLog

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-exploit-notes-81f2ceff61c3.json` (`TECH-672C65562B20D75A`)
**Source validation:** `imported`

## When to use

- windows xml eventLog
- general
- Unknown

## Steps

### 1. Read EVTX in Linux

We can parse .evtx file in Linux using evtx_dump. Now we can find sensitive information from the parsed text.

```bash
wget https://github.com/omerbenamram/evtx/releases/download/v0.8.1/evtx_dump-v0.8.1-x86_64-unknown-linux-gnu -O evtx_dump
chmod +x evtx_dump
./evtx_dump example.evtx > parsed.txt
```

### 2. Read EVTX in Linux (command 2)

We can parse .evtx file in Linux using evtx_dump. Now we can find sensitive information from the parsed text.

```bash
grep -i TargetUserName parsed.txt
grep -i TargetDomainName parsed.txt
```

### 3. Search Suspicious Activity in EVTX

Chainsaw is a command-line tool to rapidly search and hunt through Windows Forensics Artifacts.

```bash
git clone https://github.com/WithSecureLabs/chainsaw.git
cd chainsaw
cargo build --release
./chainsaw hunt evtx_files/ -s sigma/rules --mapping mapping/sigma-event-logs-all.yml
```

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
