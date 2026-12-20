---
id: script-nullattack-e58f2d
name: nullattack
description: !/usr/bin/env python3 -*- coding: utf-8 -*-
category: misc
triggers: [nullattack, miscellaneous, python]
tools: [python]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: jesusgavancho-rsactftool-954a9d231608
source_type: script
version: 1.0.0
level: advanced
depends_on: [misc-category-overview]
references: [skill:misc-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# nullattack

> Converted from a script record. **Reference only:** this is
> challenge-specific exploit or analysis code. Keep `auto: false`
> and `trusted: false` unless it is reviewed and tested against a
> fixture.

**Source:** `jesusgavancho-rsactftool-954a9d231608.json` (`TECH-0E5108A186F7707E`)
**Source validation:** `imported`

## When to use

- nullattack
- miscellaneous
- Python

## Steps

### 1. Review the documented script

!/usr/bin/env python3 -*- coding: utf-8 -*-

**Expected:** The script's inputs and assumptions match the target.

### 2. nullattack

Run the documented nullattack script with challenge-specific values.

```python
#!/usr/bin/env python3
# -*- coding: utf-8 -*-

from attacks.abstract_attack import AbstractAttack

class Attack(AbstractAttack):
    def __init__(self, timeout=60):
        super().__init__(timeout)
        self.speed = AbstractAttack.speed_enum["medium"]

    def attack(self, publickey, cipher=[], progress=True):
        """Do nothing, used for multi-key attacks that succeeded so we just print the
        private key without spending any time factoring
        """
        return (None, None)

    def test(self):
        """Nothing to test"""
        pass
```

**Expected:** The script produces the documented output or exploit result.

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
