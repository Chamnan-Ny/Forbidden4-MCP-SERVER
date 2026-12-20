---
id: challenge-macos-useful-commands-78a4f0
name: macOS Useful Commands
description: MacPEAS: https://github.com/carlospolop/PEASS-ng/tree/master/linPEAS Metasploit: https://github.com/rapid7/metasploit-framework/blob/master/modules/post/osx/gather/enum\_osx.rb SwiftBelt: https://github.com/cedowens/SwiftBelt
category: web
triggers: [macos useful commands, path_traversal, unknown, macos, useful, commands]
tools: [file]
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: shishirsub10-hacktricks-b972eeafcea0
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# macOS Useful Commands

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `shishirsub10-hacktricks-b972eeafcea0.json` (`TECH-92C5FDE6D8AC699D`)
**Source validation:** `imported`

## When to use

- macOS Useful Commands
- path_traversal
- Unknown

## Steps

### 1. Installed Software & Services

Check for suspicious applications installed and privileges over the.installed resources: Documented artifact: system_profiler SPApplicationsDataType #Installed Apps system_profiler SPFrameworksDataType #Instaled framework lsappinfo list #Installed Apps launchctl list #Services

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
