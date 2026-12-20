---
id: challenge-index-33768c
name: index (b7f7aa)
description: Below are the location of the file which contains the information of IP address and MAC address.
category: pwn
triggers: [index, heap_exploitation, unknown]
tools: [file, autopsy]
artifacts: [.ini, .txt]
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: jesusgavancho-exploit-notes-8b0ddf983cef
source_type: challenge
version: 1.0.0
level: technique
depends_on: [pwn-category-overview]
references: [skill:pwn-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# index

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-exploit-notes-8b0ddf983cef.json` (`TECH-27FD5957F94A383E`)
**Source validation:** `imported`

## When to use

- index
- heap_exploitation
- Unknown

## Steps

### 1. IP Address & MAC Address

Below are the location of the file which contains the information of IP address and MAC address.

```bash
# Look@LAN is a network monitoring tool. So if the system uses the tool, we can retrieve the information of the network.
# LANIP -> IP address
# LANNIC -> MAC address
c:\Program Files (x86)\Look@LAN\irunin.ini
```

### 2. Network Cards

The name of the network card is such like “Intel(R) PRO/1000 MT Desktop Adapter”.

```bash
c:\ProgramData\Microsoft\DiagnosticLogCSP\Collectors\DiagnosticLogCSP_Collector_DeviceProvisioning_2023_1_2_3_45_67.etl
```

### 3. PowerShell History

Sometimes PowerShell command history contains the sensitive information about the system.

```bash
c:\Users\\AppData\Roaming\Microsoft\Windows\PowerShell\PSReadline\ConsoleHost_history.txt
```

### 4. Malware History

Suspicious activities are likely detected by Windows Defender.

```bash
c:\ProgramData\Microsoft\Windows Defender\Scans\History\Service\DetectionHistory\
```

### 5. PowerShell

Also we can see event logs from a logfile in PowerShell.

```bash
Get-WinEvent -Path  .\Example.evtx -FilterXPath '*/System/*' | Sort-Object TimeCreated
```

## Placeholders to review

`LAN`, `LANIP`, `LANNIC`, `MAC`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
