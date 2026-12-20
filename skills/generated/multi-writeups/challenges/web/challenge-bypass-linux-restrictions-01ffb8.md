---
id: challenge-bypass-linux-restrictions-01ffb8
name: Bypass Linux Restrictions
description: In case you cannot execute external functions and only have access to a limited set of builtins to obtain RCE, there are some handy tricks to do it. Usually you won't be able to use all of the builtins, so you should know all your options to try to bypass the jail. Idea from devploit.\ First of all check all the shell builtins. Then here you have some recommendations:
category: web
triggers: [bypass linux restrictions, path_traversal, unknown, bypass, linux, restrictions]
tools: [nmap, curl, wget, netcat, python, strings, file]
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: shishirsub10-hacktricks-71bc92a835db
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Bypass Linux Restrictions

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `shishirsub10-hacktricks-71bc92a835db.json` (`TECH-45F0FAD6D4A4F0D8`)
**Source validation:** `imported`

## When to use

- Bypass Linux Restrictions
- path_traversal
- Unknown

## Steps

### 1. Builtins

In case you cannot execute external functions and only have access to a limited set of builtins to obtain RCE, there are some handy tricks to do it. Usually you won't be able to use all of the builtins, so you should know all your options to try to bypass the jail. Idea from devploit.\ First of all check all the shell builtins. Then here you have some recommendations:

**Expected:** # Get list of builtins declare builtins # In these cases PATH won't be set, so you can try to set it PATH="/bin" /bin/ls export PATH="/bin" declare PATH="/bin" SHELL=/bin/bash # Hex $(echo -e "\x2f\x62\x69\x6e\x2f\x6c\x73") $(echo -e "\x2f\x62\x69\x6e\x2f\x6c\x73") # Input read aaa; exec $aaa #Read more commands to execute and execute them read aaa; eval $aaa # Get "/" char using printf and env vars printf %.1s "$PWD" ## Execute /bin/ls $(printf %.1s "$PWD")bin$(printf %.1s "$PWD")ls ## To get s

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
