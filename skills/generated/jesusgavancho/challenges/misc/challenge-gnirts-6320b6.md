---
id: challenge-gnirts-6320b6
name: gnirts
description: In the main activity, we come across the following code In checkFlag(flag) we have: FLAG = "MOBISEC{}" FLAG = "<REDACTED_FLAG>" From cyber-chef I decoded the given string 10 times go get the character "-". FLAG = "<REDACTED_FLAG>" FLAG = "<REDACTED_FLAG>" According to the regex condition: FLAG = "<REDACTED_FLAG>" Each character is inserted as it is into the set chars. FLAG = "<REDACTED_FLAG>" Therefore, chars = {'-','-','-','-'}. Then it calculates the sum of ASCII values of all characters in syms. It matches with the conditions ahead. Also size is 1, since there
category: misc
triggers: [gnirts, encoding, unknown]
tools: [python, strings]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: jesusgavancho-obsidian-eba14e2daf01
source_type: challenge
version: 1.0.0
level: technique
depends_on: [misc-category-overview]
references: [skill:misc-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# gnirts

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-obsidian-eba14e2daf01.json` (`TECH-127A1DD93B67CEF8`)
**Source validation:** `imported`

## When to use

- gnirts
- encoding
- Unknown

## Steps

### 1. gnirts

In the main activity, we come across the following code In checkFlag(flag) we have: FLAG = "MOBISEC{}" FLAG = "<REDACTED_FLAG>" From cyber-chef I decoded the given string 10 times go get the character "-". FLAG = "<REDACTED_FLAG>" FLAG = "<REDACTED_FLAG>" According to the regex condition: FLAG = "<REDACTED_FLAG>" Each character is inserted as it is into the set chars. FLAG = "MOBISEC{xXxXx-012 Documented artifact: if (FlagChecker.checkFlag(MainActivity.this, flagWidget.getText().toString())) msg = "Valid flag!";

### 2. gnirts (command 2)

In the main activity, we come across the following code In checkFlag(flag) we have: FLAG = "MOBISEC{}" FLAG = "<REDACTED_FLAG>" From cyber-chef I decoded the given string 10 times go get the character "-". FLAG = "<REDACTED_FLAG>" FLAG = "<REDACTED_FLAG>" According to the regex condition: FLAG = "<REDACTED_FLAG>" Each character is inserted as it is into the set chars. FLAG = "MOBISEC{xXxXx-012 Documented artifact: if (!flag.startsWith("MOBISEC{") || !flag.endsWith("}")) return false;

### 3. gnirts (command 3)

In the main activity, we come across the following code In checkFlag(flag) we have: FLAG = "MOBISEC{}" FLAG = "<REDACTED_FLAG>" From cyber-chef I decoded the given string 10 times go get the character "-". FLAG = "<REDACTED_FLAG>" FLAG = "<REDACTED_FLAG>" According to the regex condition: FLAG = "<REDACTED_FLAG>" Each character is inserted as it is into the set chars. FLAG = "MOBISEC{xXxXx-012 Documented artifact: String core = flag.substring(8, 40); if (core.length() != 32) return false;

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
