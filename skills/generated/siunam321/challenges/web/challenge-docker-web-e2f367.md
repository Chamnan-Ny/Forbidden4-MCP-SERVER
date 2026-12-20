---
id: challenge-docker-web-e2f367
name: Docker Web
description: Overall difficulty for me (From 1-10 stars): ★★★★★★★★★★
category: web
triggers: [docker web, general, vu cyberthon 2023, docker, web]
tools: [file, docker]
artifacts: [.tar]
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: siunam321-ctf-writeups-aa996ee0f32c
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Docker Web

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `siunam321-ctf-writeups-aa996ee0f32c.json` (`TECH-092403F2B0C50DDF`)
**Source validation:** `imported`

## When to use

- Docker Web
- general
- VU Cyberthon 2023

## Steps

### 1. Enumeration

In this challenge, we can download a file: It's a TAR archive file, we can extract it via tar: As you can see, it's a Linux file system. However, I have no idea what to do next...

```bash
┌[siunam♥earth]-(~/ctf/VU-Cyberthon-2023/Web/Docker-Web)-[2023.02.25|16:20:44(HKT)]
└> file Task-docker.tar
Task-docker.tar: POSIX tar archive
```

**Expected:** ┌[siunam♥earth]-(~/ctf/VU-Cyberthon-2023/Web/Docker-Web)-[2023.02.25|16:22:32(HKT)] └> tar -xvf Task-docker.tar [...] ┌[siunam♥earth]-(~/ctf/VU-Cyberthon-2023/Web/Docker-Web)-[2023.02.25|16:22:41(HKT)] └> ls -lah total 227M drwxr-xr-x 17 siunam nam 4.0K Feb 25 16:22 . drwxr-xr-x 4 siunam nam 4.0K Feb 25 16:20 .. lrwxrwxrwx 1 siunam nam 7 Nov 30 10:04 bin -> usr/bin drwxr-xr-x 2 siunam nam 4.0K Apr 18 2022 boot drwxr-xr-x 4 siunam nam 4.0K Jan 30 15:06 dev -rwxr-xr-x 1 siunam nam 0 Jan 30 15:06 .

## Placeholders to review

`HKT`, `POSIX`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
