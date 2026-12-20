---
id: ctf-misc-games-vms-constraint-solving-part-2-de-bruijn-sequence-for-substring-coverage-bearcatctf-2026
name: CTF Misc - Games, VMs & Constraint Solving (Part 2) - De Bruijn Sequence for Substring Coverage (BearCatCTF 2026)
description: (Brown's Revenge): Server generates random n-bit binary code each round. Input must contain the code as a substring. Pass 20+ rounds with a single fixed input under a character limit.
category: misc
triggers: [de bruijn sequence for substring coverage bearcatctf 2026, general, miscellaneous, ctf, misc, games, vms, constraint, solving, part]
tools: [python, strings]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 50
network: false
validation: tested
source_playbook: ljagiello-ctf-skills-ctf-misc-games-vms-constraint-solving-pa-de-bruijn-sequence
version: 1.0.0
level: technique
depends_on: [misc-category-overview]
references: [skill:misc-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: tested
---
# CTF Misc - Games, VMs & Constraint Solving (Part 2) - De Bruijn Sequence for Substring Coverage (BearCatCTF 2026)

> Converted from a technique playbook. **Draft:** review the commands and
> replace challenge-specific values before setting `auto: true` and
> `trusted: true`.

**Source:** `ljagiello-ctf-skills-ctf-misc-games-vms-constraint-solving-pa-de-bruijn-sequence-for-substring-coverage-bearcatc-4687b16.json` (`TECH-62910F128130824C`)
**Source validation:** `tested`

## When to use

- De Bruijn Sequence for Substring Coverage (BearCatCTF 2026)
- general
- miscellaneous

## Steps

### 1. Recognize De Bruijn Sequence for Substring Coverage (BearCatCTF 2026)

(Brown's Revenge): Server generates random n-bit binary code each round. Input must contain the code as a substring. Pass 20+ rounds with a single fixed input under a character limit.

### 2. De Bruijn Sequence for Substring Coverage (BearCatCTF 2026)

Apply the documented de bruijn sequence for substring coverage (bearcatctf 2026) technique with challenge-specific parameters and inspect the result.

```python
def de_bruijn(k, n):
    """Generate de Bruijn sequence B(k, n): cyclic sequence containing
    every k-ary string of length n exactly once as a substring."""
    a = [0] * k * n
    sequence = []
    def db(t, p):
        if t > n:
            if n % p == 0:
                sequence.extend(a[1:p+1])
        else:
            a[t] = a[t - p]
            db(t + 1, p)
            for j in range(a[t - p] + 1, k):
                a[t] = j
                db(t + 1, t)
    db(1, 1)
    return sequence

# For 12-bit binary codes: B(2, 12) has length 4096
seq = ''.join(map(str, de_bruijn(2, 12)))
payload = seq + seq[:11]  # Linearize: 4096 + 11 = 4107 chars
# Every possible 12-bit code appears as a substring
```

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
