---
id: challenge-latexipy-414d8e
name: latexipy
description: Launch a challenge server: Run the author's solver:
category: misc
triggers: [latexipy, general, my ctf challenges]
tools: [netcat, docker]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: jesusgavancho-my-ctf-challenges-6b11bfe106b4
source_type: challenge
version: 1.0.0
level: technique
depends_on: [misc-category-overview]
references: [skill:misc-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# latexipy

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-my-ctf-challenges-6b11bfe106b4.json` (`TECH-4725E4A6D9C7515A`)
**Source validation:** `imported`

## When to use

- latexipy
- general
- My CTF Challenges

## Steps

### 1. Usage

Launch a challenge server: Run the author's solver:

```bash
cd build
docker compose up
```

### 2. Usage (command 2)

Launch a challenge server: Run the author's solver:

```bash
docker run -it \
    -e SECCON_HOST=localhost \
    -e SECCON_PORT=2337 \
    --network=host \
    (docker build -q ./solver)
```

### 3. Usage (command 2)

Launch a challenge server: Run the author's solver:

```bash
docker run -it \
    -e SECCON_HOST=localhost \
    -e SECCON_PORT=1337 \
    --network=host \
    (docker build -q ./solver)
```

### 4. Usage (command 2)

Launch a challenge server: Run the author's solver:

```bash
docker run -it \
    -e SECCON_HOST=localhost \
    --network=host \
    (docker build -q ./solver)
```

### 5. Usage (command 2)

Launch a challenge server: Run the author's solver:

```bash
docker run -it \
    -e SECCON_HOST=localhost \
    -e SECCON_PORT=5000 \
    --network=host \
    (docker build -q ./solution)
```

## Placeholders to review

`SECCON_HOST`, `SECCON_PORT`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
