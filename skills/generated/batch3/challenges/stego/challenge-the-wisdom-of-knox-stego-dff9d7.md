---
id: challenge-the-wisdom-of-knox-stego-dff9d7
name: The Wisdom of Knox (stego)
description: by William Knox, 1789 – 1825 I. Oh, why should the spirit of mortal be proud? Like a swift-fleeing meteor, a fast-flying cloud, A flash of the Lightning, a break of the wave, Man passes from life to his rest in the grave. II. The leaves of the oak and the willow shall fade, Be scattered around and together be laid; And the young and the old, and the low and the high, Shall molder to dust and together shall lie. III. The infant, a mother attended and, loved, The mother, that infant’s affection who proved, The husband, that mother and infant who blessed, Each, all, are away to their dwellings of
category: stego
triggers: [the wisdom of knox stego, audio_steganography, 2023 deadface ctf, wisdom, knox, stego]
tools: [file, cyberchef]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: joannebiltz-ctf-writeups-cabe7028e658
source_type: challenge
version: 1.0.0
level: technique
depends_on: [stego-category-overview]
references: [skill:stego-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# The Wisdom of Knox (stego)

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `joannebiltz-ctf-writeups-cabe7028e658.json` (`TECH-41930D6EF9F02462`)
**Source validation:** `imported`

## When to use

- The Wisdom of Knox (stego)
- audio_steganography
- 2023 Deadface CTF

## Steps

### 1. Introduction

by William Knox, 1789 – 1825 I. Oh, why should the spirit of mortal be proud? Like a swift-fleeing meteor, a fast-flying cloud, A flash of the Lightning, a break of the wave, Man passes from life to his rest in the grave. II. The leaves of the oak and the willow shall fade, Be scattered around and together be laid; And the young and the old, and the low and the high, Shall molder to dust and together shall lie. III. The infant, a mother attended and, loved, The mother, that infant’s affection wh Documented artifact: You are given a text file that contains the entire poem. ## Solution The attached file is a text file with the entire poem and code at the very bottom. `Infra vexillum secretum est` `heP3fXSv8WpeAaBwXNnKv1xjUDfdauBjhVhMwjxnFPfQ2Zin4gKXN7o5pKjxYdotNz5ern57Dk2xX` Infra vexillum secretum est means `Below is the secret flag` in Latin. Using [CyberChef](https://gchq.github.io/CyberChef/) magic on `heP3fXSv8WpeAaBwXNnKv1xjUDfdauBjhVhMwjxnFPfQ2Zin4gKXN7o5pKjxYdotNz5ern57Dk2xX` we 

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
