---
id: challenge-smbexec-scexec-33ab5f
name: SmbExec/ScExec
description: Smbexec is a tool used for remote command execution on Windows systems, similar to Psexec, but it avoids placing any malicious files on the target system.
category: misc
triggers: [smbexec scexec, general, unknown, smbexec, scexec]
tools: []
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: shishirsub10-hacktricks-602a577caece
source_type: challenge
version: 1.0.0
level: technique
depends_on: [misc-category-overview]
references: [skill:misc-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# SmbExec/ScExec

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `shishirsub10-hacktricks-602a577caece.json` (`TECH-F58491735AAB6A3F`)
**Source validation:** `imported`

## When to use

- SmbExec/ScExec
- general
- Unknown

## Steps

### 1. Key Points about **SMBExec**

It operates by creating a temporary service (for example, "BTOBTO") on the target machine to execute commands via cmd.exe (%COMSPEC%), without dropping any binaries. Despite its stealthy approach, it does generate event logs for each command executed, offering a form of non-interactive "shell". The command to connect using Smbexec looks like this:

```bash
smbexec.py WORKGROUP/genericuser:genericpassword@{target_ip}
```

### 2. Commands Example

Creating and starting the service can be accomplished with the following commands: FOr further details check https://blog.ropnop.com/using-credentials-to-own-windows-boxes-part-2-psexec-and-services/

```bash
sc create [ServiceName] binPath= "cmd.exe /c [PayloadCommand]"
sc start [ServiceName]
```

## Placeholders to review

`WORKGROUP`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
