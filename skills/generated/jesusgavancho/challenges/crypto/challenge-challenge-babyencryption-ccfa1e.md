---
id: challenge-challenge-babyencryption-ccfa1e
name: Challenge: BabyEncryption
description: You are after an organised crime group which is responsible for the illegal weapon market in your country. As a secret agent, you have infiltrated the group enough to be included in meetings with clients. During the last negotiation, you found one of the confidential messages for the customer. It contains crucial information about the delivery. Do you think you can decrypt it?
category: crypto
triggers: [challenge babyencryption, general, ctf 11, challenge, babyencryption]
tools: [python, file]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: jesusgavancho-ctf11-858bd37fbe7e
source_type: challenge
version: 1.0.0
level: technique
depends_on: [crypto-category-overview]
references: [skill:crypto-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Challenge: BabyEncryption

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-ctf11-858bd37fbe7e.json` (`TECH-6524F47DAD856926`)
**Source validation:** `imported`

## When to use

- Challenge: BabyEncryption
- general
- CTF 11

## Steps

### 1. SOLUTION OUTPUT

python solution.py

```bash
python .\apuromafo_Solution.py

[+] Datos cargados. Iniciando análisis de transformación:

 IDX  |  HEX   |  DEC  |      ECUACIÓN (paso a paso)      |  RES  | CHAR
-------------------------------------------------------------------------
  0   |  0x6e  |  110  |      (110 - 18) * 179 % 256      |   84  |   T
  1   |  0x0a  |   10  |      ( 10 - 18) * 179 % 256      |  104  |   h
  2   |  0x93  |  147  |      (147 - 18) * 179 % 256      |   51  |   3
  3   |  0x72  |  114  |      (114 - 18) * 179 % 256      |   32  |
  4   |  0xec  |  236  |      (236 - 18) * 179 % 256      |  110  |   n
  5   |  0x49  |   73  |      ( 73 - 18) * 179 % 256      |  117  |   u
  6   |  0xa3  |  163  |      (163 - 18) * 179 % 256      |   99  |   c
  7   |  0xf6  |  246  |      (246 - 18) * 179 % 256      |  108  |   l
  8   |  0x93  |  147  |      (147 - 18) * 179 % 256      |   51  |   3
  9   |  0x0e  |   14  |      ( 14 - 18) * 179 % 256      |   52  |   4
 10   |  0xd8  |  216  |      (216 - 18) * 179 % 256      |  114  |   r
 11   |  0x72  |  114  |      (114 - 18) * 179 % 256      |   32  |
 12   |  0x3f  |   63  |      ( 63 - 18) * 179 % 256      |  119  |   w
 13   |  0x9d  |  157  |      (157 - 18) * 179 % 256      |   49  |   1
 14   |  0xf6  |  246  |      (246 - 18) * 179 % 256      |  108  |   l
 15   |  0xf6  |  246  |      (246 - 18) * 179 % 256      |  108  |   l
 16   |  0x72  |  114  |      (114 - 18) * 179 % 256      |   32  |
 17   |  0x0e  |   14  |      ( 14 - 18) * 179 % 256      |   52  |   4
 18   |  0xd8  |  216  |      (216 - 18) * 179 % 256      |  114  |   r
 19   |  0xd8  |  216  |      (216 - 18) * 179 % 256      |  114  |   r
                                    ...

============================================================
MANTRA / FLAG DESCRIPTO:
------------------------------------------------------------
Th3 nucl34r w1ll 4rr1v3 0n fr1d4y.
<REDACTED_FLAG>
============================================================
```

## Placeholders to review

`IDX`, `HEX`, `DEC`, `RES`, `CHAR`, `MANTRA`, `DESCRIPTO`, `REDACTED_FLAG`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
