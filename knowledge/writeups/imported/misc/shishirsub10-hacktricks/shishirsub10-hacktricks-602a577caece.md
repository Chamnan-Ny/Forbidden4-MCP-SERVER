# SmbExec/ScExec

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-F58491735AAB6A3F`
> Repository: shishirsub10/hacktricks
> Original path: windows-hardening/lateral-movement/smbexec.md
> Source: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/windows-hardening/lateral-movement/smbexec.md
> License: custom/see LICENSE
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

Smbexec is a tool used for remote command execution on Windows systems, similar to Psexec, but it avoids placing any malicious files on the target system.

## Concept

Smbexec is a tool used for remote command execution on Windows systems, similar to Psexec, but it avoids placing any malicious files on the target system.

## Objective

Reproduce the documented solution for SmbExec/ScExec and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Key Points about **SMBExec
- Commands Example

## Phases

### analysis: Key Points about **SMBExec**

It operates by creating a temporary service (for example, "BTOBTO") on the target machine to execute commands via cmd.exe (%COMSPEC%), without dropping any binaries. Despite its stealthy approach, it does generate event logs for each command executed, offering a form of non-interactive "shell". The command to connect using Smbexec looks like this:

```bash
smbexec.py WORKGROUP/genericuser:genericpassword@{target_ip}
```

### analysis: Commands Example

Creating and starting the service can be accomplished with the following commands: FOr further details check https://blog.ropnop.com/using-credentials-to-own-windows-boxes-part-2-psexec-and-services/

```bash
sc create [ServiceName] binPath= "cmd.exe /c [PayloadCommand]"
sc start [ServiceName]
```

## Source

- Repository: `shishirsub10/hacktricks`
- Path: `windows-hardening/lateral-movement/smbexec.md`
- Commit: `fcad8c5032a6cd8acbc7efe7ec98c91c36953915`
- URL: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/windows-hardening/lateral-movement/smbexec.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
