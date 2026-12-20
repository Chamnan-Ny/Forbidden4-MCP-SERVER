---
id: challenge-fourtune-ctf-solution-246db2
name: Fourtune CTF Solution
description: It is not required to get the exact image to bypass AI Corp's Identity Verification, It is only required to acquire an image that the neural network thinks is the exact image. A network can be actually trained to do exactly this, by misusing the power :zap: of backpropagation. Backpropagation begins at the back of the network and subsequently ”tells” each layer how to modify itself to generate the output the next one requires. Now, if we take an existing network and simply add some layers in-front of it, we can use backpropagation to tell these layers how to generate the inputs it needs to pro
category: web
triggers: [fourtune ctf solution, path_traversal, fourtune ml ctf challenge, fourtune, ctf, solution]
tools: [python, file, docker]
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: jesusgavancho-machine-learning-ctf-challenges-c7c5df3d6fdc
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Fourtune CTF Solution

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-machine-learning-ctf-challenges-c7c5df3d6fdc.json` (`TECH-0C818AB36521AE8C`)
**Source validation:** `imported`

## When to use

- Fourtune CTF Solution
- path_traversal
- Fourtune ML CTF Challenge

## Steps

### 1. Documented command 1

Run the documented command 1 and inspect its output. Documented artifact:

### 2. Documented command 2

Run the documented command 2 and inspect its output. Documented artifact:

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
