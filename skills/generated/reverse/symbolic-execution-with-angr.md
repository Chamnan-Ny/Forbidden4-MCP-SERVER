---
id: symbolic-execution-with-angr
name: Symbolic execution with angr
description: Load a binary, find/avoid addresses, constrain stdin/argv, and solve flag checkers.
category: reverse
triggers: [angr, symbolic execution, flag checker, symbolic, execution]
tools: [angr, z3]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 50
network: false
validation: imported
source_playbook: gap-symbolic-execution-with-angr
source_type: technique
version: 1.0.0
level: technique
depends_on: [reverse-category-overview]
references: [skill:reverse-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Symbolic execution with angr

> Converted from a technique playbook. **Draft:** review the commands and
> replace challenge-specific values before setting `auto: true` and
> `trusted: true`.

**Source:** `gap-symbolic-execution-with-angr.json` (`TECH-4B2A3EA1D64AF7FB`)
**Source validation:** `imported`

## When to use

- angr
- symbolic execution
- flag checker

## Steps

### 1. Load and explore

Create a project, set the entry/state, and find the success/failure addresses.

```bash
p = angr.Project('./chall')
s = p.factory.entry_state()
```

**Expected:** A path to the check.

### 2. Constrain input

Symbolize stdin/argv with the expected length and format.

```bash
s = p.factory.full_init_state(stdin=angr.SimFile)
```

**Expected:** Symbolic input.

### 3. Solve

Use find/avoid and the simulation manager to reach success.

```bash
simgr.explore(find=0x401234, avoid=0x401300)
```

**Expected:** A concrete input.

### 4. Validate

Run the binary with the solution and capture the flag.

**Expected:** Flag.

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
