---
id: challenge-compressor-bbc5c2
name: Compressor
description: Public ctf 11 write-up for Compressor.
category: misc
triggers: [compressor, general, ctf 11]
tools: [netcat, python]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: jesusgavancho-ctf11-0dda3d546398
source_type: challenge
version: 1.0.0
level: technique
depends_on: [misc-category-overview]
references: [skill:misc-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Compressor

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-ctf11-0dda3d546398.json` (`TECH-5D86BC4982DC1AEB`)
**Source validation:** `imported`

## When to use

- Compressor
- general
- CTF 11

## Steps

### 1. Documented command 1

Run the documented command 1 and inspect its output.

**Expected:** ┌──(randark ㉿ kali)-[~] └─$ nc {target_ip} 42473 [*] Directory to work in: P0V6S4WIdBFtxJaxC2lvaNx4RY7xttki Component List: +===============+ | | | 1. Head 🤖 | | 2. Torso 🦴 | | 3. Hands 💪 | | 4. Legs 🦵 | | | +===============+ [*] Choose component: 1 [*] Sub-directory to work in: P0V6S4WIdBFtxJaxC2lvaNx4RY7xttki/Head Actions: 1. Create artifact 2. List directory (pwd; ls -la) 3. Compress artifact (zip .zip ) 4. Change directory (cd ) 5. Clean directory (rm -rf ./*) 6. Exit [*] Choose action: 1 In

### 2. Documented command 2

Run the documented command 2 and inspect its output.

### 3. Documented command 3

Run the documented command 3 and inspect its output.

### 4. Documented command 4

Run the documented command 4 and inspect its output.

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
