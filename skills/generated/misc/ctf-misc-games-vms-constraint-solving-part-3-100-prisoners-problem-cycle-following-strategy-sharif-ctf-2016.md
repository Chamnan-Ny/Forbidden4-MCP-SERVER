---
id: ctf-misc-games-vms-constraint-solving-part-3-100-prisoners-problem-cycle-following-strategy-sharif-ctf-2016
name: CTF Misc - Games, VMs & Constraint Solving (Part 3) - 100 Prisoners Problem / Cycle-Following Strategy (Sharif CTF 2016)
description: The classic 100 prisoners problem appears in CTF challenges as an "impossible" probability game:
category: misc
triggers: [100 prisoners problem cycle-following strategy sharif ctf 20, general, miscellaneous, ctf, misc, games, vms, constraint, solving, part]
tools: [python]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 50
network: false
validation: tested
source_playbook: ljagiello-ctf-skills-ctf-misc-games-vms-constraint-solving-pa-100-prisoners-prob
version: 1.0.0
level: technique
depends_on: [misc-category-overview]
references: [skill:misc-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: tested
---
# CTF Misc - Games, VMs & Constraint Solving (Part 3) - 100 Prisoners Problem / Cycle-Following Strategy (Sharif CTF 2016)

> Converted from a technique playbook. **Draft:** review the commands and
> replace challenge-specific values before setting `auto: true` and
> `trusted: true`.

**Source:** `ljagiello-ctf-skills-ctf-misc-games-vms-constraint-solving-pa-100-prisoners-problem-cycle-following-strategy-sha-1c9d9e2.json` (`TECH-2BB937B6184B3423`)
**Source validation:** `tested`

## When to use

- 100 Prisoners Problem / Cycle-Following Strategy (Sharif CTF 2016)
- general
- miscellaneous

## Steps

### 1. Recognize 100 Prisoners Problem / Cycle-Following Strategy (Sharif CTF 2016)

The classic 100 prisoners problem appears in CTF challenges as an "impossible" probability game:

### 2. 100 Prisoners Problem / Cycle-Following Strategy (Sharif CTF 2016)

Apply the documented 100 prisoners problem / cycle-following strategy (sharif ctf 2016) technique with challenge-specific parameters and inspect the result.

```python
def solve_prisoners(boxes):
    """Follow cycle starting from own number"""
    N = len(boxes)
    results = []
    for prisoner in range(N):
        current = prisoner
        found = False
        for _ in range(N // 2):
            if boxes[current] == prisoner:
                found = True
                break
            current = boxes[current]  # Follow the cycle
        results.append(found)
    return all(results)
```

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
