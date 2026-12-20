---
id: challenge-firmware-analysis-fc4f7d
name: firmware analysis
description: The following tools are useful for static analysis. Firmwalker firmware-mod-kit
category: pwn
triggers: [firmware analysis, general, unknown, firmware, analysis]
tools: [gdb, file, binwalk]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: jesusgavancho-exploit-notes-cfce7f27d05f
source_type: challenge
version: 1.0.0
level: technique
depends_on: [pwn-category-overview]
references: [skill:pwn-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# firmware analysis

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-exploit-notes-cfce7f27d05f.json` (`TECH-8CED0E7BBA0C0DC2`)
**Source validation:** `imported`

## When to use

- firmware analysis
- general
- Unknown

## Steps

### 1. Static Analysis

The following tools are useful for static analysis. Firmwalker firmware-mod-kit

```bash
file ./firmware

binwalk ./firmware
# -M: Matryosika (recursively) scan extracted files
# -r: Delete carved files after extracting
# -e: Extract known file types
binwalk -Mre ./firmware
# -E: Calculate file entropy
# -N: Do not generate an entropy plot graph
binwalk -EN ./firmware

# firmware-mod-kit
./extract-firmware.sh ./firmware
```

### 2. Using FIRMADYNE

FIRMADYNE is a platform for emulation and dynamic analysis of Linux-based firmware. The analysis will start. Copy the ip address in the output as below. In local machine, port forward using the ip. Now we can access to http://127.0.0.1:8081/

```bash
# Analyze and emulate the system
./fat.py example.squashfs
```

**Expected:** output as below.

### 3. Using FIRMADYNE (command 2)

FIRMADYNE is a platform for emulation and dynamic analysis of Linux-based firmware. The analysis will start. Copy the ip address in the output as below. In local machine, port forward using the ip. Now we can access to http://127.0.0.1:8081/

```bash
Network interfaces: [('brtrunk', '{target_ip}')]
```

**Expected:** output as below.

### 4. Using FIRMADYNE (command 3)

FIRMADYNE is a platform for emulation and dynamic analysis of Linux-based firmware. The analysis will start. Copy the ip address in the output as below. In local machine, port forward using the ip. Now we can access to http://127.0.0.1:8081/

```bash
ssh -L 8081:{target_ip}:80 remote-user@
```

**Expected:** output as below.

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
