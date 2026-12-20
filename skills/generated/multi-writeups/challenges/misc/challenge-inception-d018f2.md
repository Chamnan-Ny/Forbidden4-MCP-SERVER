---
id: challenge-inception-d018f2
name: Inception
description: Which redirects to a url containing this(flagNetOn.txt):
category: misc
triggers: [inception, encoding, unknown]
tools: [file]
artifacts: [.txt]
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: xnomas-neton-writeups-2021-077613015b0b
source_type: challenge
version: 1.0.0
level: technique
depends_on: [misc-category-overview]
references: [skill:misc-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Inception

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `xnomas-neton-writeups-2021-077613015b0b.json` (`TECH-C94EACE69C1170D0`)
**Source validation:** `imported`

## When to use

- Inception
- encoding
- Unknown

## Steps

### 1. First image

Which redirects to a url containing this(flagNetOn.txt): Documented artifact: PD94bWwgdmVyc2lvbj0iMS4wIiBlbmNvZGluZz0iVVRGLTgiPz4KPHN2ZyB2ZXJzaW9uPSIxLjEiIGJhc2VQcm9maWxlPSJ0aW55IiB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHdpZHRoPSIyMDAiIGhlaWdodD0iMjAwIj4KPHJlY3Qgc2hhcGUtcmVuZGVyaW5nPSJvcHRpbWl6ZVNwZWVkIiAgeD0iMCIgeT0iMCIgd2lkdGg9IjIwMCIgaGVpZ2h0PSIyMDAiIGZpbGw9IndoaXRlIiAvPgo8cmVjdCBzaGFwZS1yZW5kZXJpbmc9Im9wdGltaXplU3BlZWQiICB4PSIxMiIgeT0iMTIiIHdpZHRoPSI3IiBoZWlnaHQ9IjciIGZpbGw9ImJsYWNrIiAvPgo8cmVjdCB.........sYWNrIiAvPjwvc3ZnPg==

### 2. First image (command 2)

Which redirects to a url containing this(flagNetOn.txt): Documented artifact: <rect shape-rendering="optimizeSpeed" x="138" y="12" width="7" heig

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
