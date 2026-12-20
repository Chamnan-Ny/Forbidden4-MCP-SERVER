---
id: challenge-imported-html-0ae595
name: Imported HTML
description: Public cyber apocalypse 2023 write-up for Imported HTML.
category: reverse
triggers: [imported html, decompilation, cyber apocalypse 2023, imported, html]
tools: [python, gdb, strings, file]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: siunam321-ctf-writeups-aa148c98811e
source_type: challenge
version: 1.0.0
level: technique
depends_on: [reverse-category-overview]
references: [skill:reverse-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
optional_tools: [ghidra]
---
# Imported HTML

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `siunam321-ctf-writeups-aa148c98811e.json` (`TECH-BC31B0CF89CC4394`)
**Source validation:** `imported`

## When to use

- Imported HTML
- decompilation
- Cyber Apocalypse 2023

## Steps

### 1. Documented command 1

Run the documented command 1 and inspect its output. Documented artifact: > Note: I'm using `gef` gdb plugin. `0x401172`.

### 2. Documented command 2

Run the documented command 2 and inspect its output.

**Expected:** **Again, use `gdb` to disassemble the `main()` function:**

### 3. Documented command 3

Run the documented command 3 and inspect its output.

**Expected:** 5.

### 4. Documented command 4

Run the documented command 4 and inspect its output.

**Expected:** **Now, we can run the `license` executable:**

### 5. Documented command 5

Run the documented command 5 and inspect its output.

**Expected:** **In here, we can use a command called `strings` to list out all the strings in this executable:**

### 6. Documented command 6

Run the documented command 6 and inspect its output.

**Expected:** **In here, we see there's some interesting strings:**

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
