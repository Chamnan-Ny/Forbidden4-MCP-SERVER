---
id: challenge-gunship-f85378
name: Gunship
description: Public ctf 11 write-up for Gunship.
category: web
triggers: [gunship, prototype_pollution, ctf 11]
tools: [python]
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: jesusgavancho-ctf11-4e6d90a9bddc
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Gunship

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-ctf11-4e6d90a9bddc.json` (`TECH-455515A0B481E706`)
**Source validation:** `imported`

## When to use

- Gunship
- prototype_pollution
- CTF 11

## Steps

### 1. Documented command 1

Run the documented command 1 and inspect its output. Documented artifact: 在页面底部发现一个输入框 根据 POST 发送的路由，定位到

### 2. Documented command 2

Run the documented command 2 and inspect its output. Documented artifact: 参考以下两个文章 - [How AST Injection and Prototype Pollution Ignite Threats | by rayepeng | Medium](https://rayepeng.medium.com/how-ast-injection-and-prototype-pollution-ignite-threats-abb165164a68) - [一文带你理解 AST Injection - 先知社区](https://xz.aliyun.com/t/12635?time__1311=mqmhDvqIx%2BOKDsD7GQ0%3DQoqWqGIxG%3D%2B5b4D&alichlgref=https%3A%2F%2Fwww.google.com%2F) 编写攻击 exp

### 3. Documented command 3

Run the documented command 3 and inspect its output.

**Expected:** 对网站进行交互

### 4. Documented command 4

Run the documented command 4 and inspect its output.

### 5. Documented command 5

Run the documented command 5 and inspect its output.

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
