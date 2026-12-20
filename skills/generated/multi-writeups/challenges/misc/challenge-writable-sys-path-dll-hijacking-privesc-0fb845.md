---
id: challenge-writable-sys-path-dll-hijacking-privesc-0fb845
name: Writable Sys Path +Dll Hijacking Privesc
description: If you found that you can write in a System Path folder (note that this won't work if you can write in a User Path folder) it's possible that you could escalate privileges in the system. In order to do that you can abuse a Dll Hijacking where you are going to hijack a library being loaded by a service or process with more privileges than yours, and because that service is loading a Dll that probably doesn't even exist in the entire system, it's going to try to load it from the System Path where you can write. For more info about what is Dll Hijackig check: {% content-ref url="./" %} . {% endco
category: misc
triggers: [writable sys path +dll hijacking privesc, general, unknown, writable, sys, path, dll, hijacking, privesc]
tools: [file]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: shishirsub10-hacktricks-552dbed9f070
source_type: challenge
version: 1.0.0
level: technique
depends_on: [misc-category-overview]
references: [skill:misc-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Writable Sys Path +Dll Hijacking Privesc

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `shishirsub10-hacktricks-552dbed9f070.json` (`TECH-C3856F79A449FD22`)
**Source validation:** `imported`

## When to use

- Writable Sys Path +Dll Hijacking Privesc
- general
- Unknown

## Steps

### 1. Finding a missing Dll

The first thing you need is to identify a process running with more privileges than you that is trying to load a Dll from the System Path you can write in. The problem in this cases is that probably thoses processes are already running. To find which Dlls are lacking the services you need to launch procmon as soon as possible (before processes are loaded). So, to find lacking .dlls do: Create the folder C:\privesc_hijacking and add the path C:\privesc_hijacking to System Path env variable. You c

**Expected:** # Set the folder path to create and check events for $folderPath = "C:\privesc_hijacking" # Create the folder if it does not exist if (!(Test-Path $folderPath -PathType Container)) { New-Item -ItemType Directory -Path $folderPath | Out-Null } # Set the folder path in the System environment variable PATH $envPath = [Environment]::GetEnvironmentVariable("PATH", "Machine") if ($envPath -notlike "*$folderPath*") { $newPath = "$envPath;$folderPath" [Environment]::SetEnvironmentVariable("PATH", $newPa

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
