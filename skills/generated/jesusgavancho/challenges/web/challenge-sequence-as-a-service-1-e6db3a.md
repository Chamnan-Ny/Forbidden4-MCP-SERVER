---
id: challenge-sequence-as-a-service-1-e6db3a
name: Sequence as a Service 1
description: I've heard that SaaS is very popular these days. So, I developed it, too. You can access it here. Note: It is possible to solve SaaS 2 even if you don't solve SaaS 1.
category: web
triggers: [sequence as a service 1, general, my ctf challenges, sequence, service]
tools: [docker]
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: jesusgavancho-my-ctf-challenges-842a7a0aa474
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Sequence as a Service 1

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-my-ctf-challenges-842a7a0aa474.json` (`TECH-646ED9E784664E5C`)
**Source validation:** `imported`

## When to use

- Sequence as a Service 1
- general
- My CTF Challenges

## Steps

### 1. Usage

Launch a challenge server: Run the author's solver:

```bash
docker compose up
```

### 2. Usage (command 2)

Launch a challenge server: Run the author's solver:

```bash
docker run -it \
    -e SECCON_URL=http://localhost:3000 \
    --network=host \
    (docker build -q ./solver)
```

## Placeholders to review

`SECCON_URL`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
