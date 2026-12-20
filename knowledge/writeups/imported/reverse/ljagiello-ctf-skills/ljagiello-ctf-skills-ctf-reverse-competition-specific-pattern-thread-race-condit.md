# CTF Reverse - Competition-Specific Patterns (Part 3) - Thread Race Condition with Signed Integer Overflow (Codegate 2017)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-F301A6F3599A63E7`
> Repository: ljagiello/ctf-skills
> Original path: ctf-reverse/patterns-ctf-3.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-reverse/patterns-ctf-3.md#thread-race-condition-with-signed-integer-overflow-codegate-2017
> License: MIT
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** CTF Skills
**Difficulty:** 

## Description

(Hunting): A game binary uses thread-unsafe skill selection. The attack thread checks skill_id <= 4 using signed comparison, then sleeps briefly before applying damage. During the sleep, switch to a different skill. The fireball skill uses cdqe (sign-extend EAX to RAX), converting 0xFFFFFFFF (icesword damage) to -1 as a signed 64-bit value. Subtracting -1 from the boss's HP (0x7FFFFFFFFFFFFFFF) causes signed overflow to a negative value, killing the boss.

## Concept

Apply the documented Thread Race Condition with Signed Integer Overflow (Codegate 2017) technique when a challenge shows the same pattern.

## Objective

Apply the documented Thread Race Condition with Signed Integer Overflow (Codegate 2017) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- (Hunting): A game binary uses thread-unsafe skill selection. The attack thread checks skill_id <= 4 using signed comparison, then sleeps briefly before applying damage. During the
- Thread Race Condition with Signed Integer Overflow (Codegate 2017)

## Tools

python

## Phases

### analysis: Recognize Thread Race Condition with Signed Integer Overflow (Codegate 2017)

(Hunting): A game binary uses thread-unsafe skill selection. The attack thread checks skill_id <= 4 using signed comparison, then sleeps briefly before applying damage. During the sleep, switch to a different skill. The fireball skill uses cdqe (sign-extend EAX to RAX), converting 0xFFFFFFFF (icesword damage) to -1 as a signed 64-bit value. Subtracting -1 from the boss's HP (0x7FFFFFFFFFFFFFFF) causes signed overflow to a negative value, killing the boss.

### exploitation: Thread Race Condition with Signed Integer Overflow (Codegate 2017)

Apply the documented thread race condition with signed integer overflow (codegate 2017) technique with challenge-specific parameters and inspect the result.

```python
# Race condition exploit:
# Thread A: select fireball (skill_id=2, passes  0xFFFFFFFFFFFFFFFF (-1 signed)
# boss_hp -= (-1) -> boss_hp = 0x7FFFFFFFFFFFFFFF + 1 = negative -> dead

import time, threading
def race():
    select_skill(2)  # fireball - passes bounds check
    time.sleep(0.001)
    select_skill(5)  # icesword - race into damage calculation
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-reverse/patterns-ctf-3.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-reverse/patterns-ctf-3.md#thread-race-condition-with-signed-integer-overflow-codegate-2017

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
