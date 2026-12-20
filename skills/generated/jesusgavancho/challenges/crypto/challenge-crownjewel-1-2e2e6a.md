---
id: challenge-crownjewel-1-2e2e6a
name: CrownJewel-1
description: 攻击者可滥用 vssadmin 实用程序创建卷影快照，然后提取 NTDS.dit 等敏感文件，绕过安全机制。确定卷影复制服务进入运行状态的时间。 TODO 未完成
category: crypto
triggers: [crownjewel-1, general, ctf 11]
tools: [sherlock]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: jesusgavancho-ctf11-edf624591777
source_type: challenge
version: 1.0.0
level: technique
depends_on: [crypto-category-overview]
references: [skill:crypto-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# CrownJewel-1

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-ctf11-edf624591777.json` (`TECH-B0B4C17BB58C7843`)
**Source validation:** `imported`

## When to use

- CrownJewel-1
- general
- CTF 11

## Steps

### 1. Task 1

攻击者可滥用 vssadmin 实用程序创建卷影快照，然后提取 NTDS.dit 等敏感文件，绕过安全机制。确定卷影复制服务进入运行状态的时间。 TODO 未完成 Documented artifact: ## Task 2 >

### 2. Task 1 (command 2)

攻击者可滥用 vssadmin 实用程序创建卷影快照，然后提取 NTDS.dit 等敏感文件，绕过安全机制。确定卷影复制服务进入运行状态的时间。 TODO 未完成 Documented artifact: ## Task 3 >

### 3. Task 1 (command 3)

攻击者可滥用 vssadmin 实用程序创建卷影快照，然后提取 NTDS.dit 等敏感文件，绕过安全机制。确定卷影复制服务进入运行状态的时间。 TODO 未完成 Documented artifact: ## Task 4 >

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
