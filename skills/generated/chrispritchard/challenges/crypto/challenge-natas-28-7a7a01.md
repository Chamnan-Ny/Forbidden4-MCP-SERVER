---
id: challenge-natas-28-7a7a01
name: Natas 28
description: This one was very hard, and I had to get a full tutorial to figure it out. But I learnt a lot, and all the code used is my own so I am happy.
category: crypto
triggers: [natas 28, aes, unknown, natas]
tools: []
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: chrispritchard-ctf-writeups-f4829bce59da
source_type: challenge
version: 1.0.0
level: technique
depends_on: [crypto-category-overview]
references: [skill:crypto-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Natas 28

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `chrispritchard-ctf-writeups-f4829bce59da.json` (`TECH-DE7DF952A543BC40`)
**Source validation:** `imported`

## When to use

- Natas 28
- aes
- Unknown

## Steps

### 1. ECB attack stage

EBC is vulnerable because if can control some of the plaintext (as we can here), you can derive the rest of the plain text by exploiting the block cypher: expand your text with the same characters until two blocks are identical, at which point you know both blocks contain just your characters. Then reduce your characters by one and note the resulting value (which is generated from your characters plus one character of the text you are recovering). Then submit your characters plus all 256 byte co

### 2. Exploit stage

Assuming the script is something like SELECT * FROM Jokes WHERE text LIKE '%string%' we need to inject something like ' UNION ALL SELECT password FROM Users #. However, as mentioned, we cannot submit a ' to break out of the LIKE through the query - it would get escaped with \'. However HOWEVER, if we can stick the injected plaintext in such a way that the \' overlap a block boundary, we can copy the block with just the ' (!), then inject this block into a simpler query to get the ' we want!!! Th

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
