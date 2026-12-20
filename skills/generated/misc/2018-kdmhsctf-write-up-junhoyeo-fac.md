---
id: 2018-kdmhsctf-write-up-junhoyeo-fac
name: 2018 KDMHSCTF ìŸ‹ì—€ Write-up :: JunhoYeo - FAC.
description: B env x="() ( :;}:/bin/cat ~/flag' ~/echo 2 A| = SRCH7} usage7t BLE|CHAAY ~/echox 2 ASSRAYL| Sey 77} pst
category: misc
triggers: [init, general, miscellaneous, kdmhsctf, write-up, junhoyeo, fac.]
tools: [netcat, python]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 50
network: false
validation: imported
source_playbook: junhoyeo-writeups-4f0c6c2cd36efa
source_type: technique
version: 1.0.0
level: technique
depends_on: [misc-category-overview]
references: [skill:misc-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# 2018 KDMHSCTF ìŸ‹ì—€ Write-up :: JunhoYeo - FAC.

> Converted from a technique playbook. **Draft:** review the commands and
> replace challenge-specific values before setting `auto: true` and
> `trusted: true`.

**Source:** `junhoyeo-writeups-4f0c6c2cd36efa.json` (`TECH-8A1051201E473E64`)
**Source validation:** `imported`

## When to use

- INIT
- general
- miscellaneous

## Steps

### 1. Recognize FAC.

AA AA Blo] NECHE ome AS USS solo Bp

### 2. FAC.

Apply the documented fac. technique with challenge-specific parameters and inspect the result.

```bash
$a = 's'.'y'.'stem';

echo $a("tail -n +1 -- *.php');
>
```

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
