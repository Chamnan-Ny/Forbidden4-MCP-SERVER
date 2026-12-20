---
id: challenge-picoctf-670844
name: picoctf
description: Public picoctf write-up for picoctf.
category: reverse
triggers: [picoctf, decompilation]
tools: [file]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: jesusgavancho-obsidian-912fb8ad2394
source_type: challenge
version: 1.0.0
level: technique
depends_on: [reverse-category-overview]
references: [skill:reverse-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# picoctf

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-obsidian-912fb8ad2394.json` (`TECH-5D67553B5E341001`)
**Source validation:** `imported`

## When to use

- picoctf
- decompilation

## Steps

### 1. ARMssembly1

Assemble the listing: Decompile the object file:

```bash
#include

int func(int param_1) {
  return 0xd2a - param_1;
}

int main(undefined8 param_1,long param_2) {
  int iVar1;

  iVar1 = atoi(*(char **)(param_2 + 8));
  iVar1 = func(iVar1);
  if (iVar1 == 0) {
    iVar1 = puts("You win!");
  }
  else {
    iVar1 = puts("You Lose :(");
  }
  return iVar1;
}
```

**Expected:** $ aarch64-linux-gnu-gcc -static -c chall_1.S

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
