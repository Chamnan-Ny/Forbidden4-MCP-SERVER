---
id: challenge-crypto1b-839742
name: crypto1b
description: Original String: Inside the file where the ciphered string was I found the following: from the hint we can guess that there are 5 rails, and we know the encrypted string, we also get a hint telling us to do the cipher "upside down", which means having an offset of rails-1. so all that's left now is coding! for this I made a python script. Decoded String: Finding the clip was easy enough, after a few tries I got the basic spelling down, but it didn't work, so I checked the cipher result again, and was happy to find I only needed to add 2 c's to the end. At the end the password was: And so I use
category: web
triggers: [crypto1b, general, cct 2019]
tools: [python, file]
artifacts: [.zip]
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: jesusgavancho-writeups-75ffde2ebc4a
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# crypto1b

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-writeups-75ffde2ebc4a.json` (`TECH-C4E5F88790D71D22`)
**Source validation:** `imported`

## When to use

- crypto1b
- general
- Cct 2019

## Steps

### 1. Solution

Original String: Inside the file where the ciphered string was I found the following: from the hint we can guess that there are 5 rails, and we know the encrypted string, we also get a hint telling us to do the cipher "upside down", which means having an offset of rails-1. so all that's left now is coding! for this I made a python script. Decoded String: Finding the clip was easy enough, after a few tries I got the basic spelling down, but it didn't work, so I checked the cipher result again, an

**Expected:** n h newuhe eddre nect tota ufyaolim7ter val lcy vsf slAroeeoiroigtatradetlno o pek ?Sl n aee s epeth atedpairu hsg?Hot oe.wygoelrfo 93aei alsw'e elntte l o.A eat o,b' by le frnsk,nt tes uv hl o ir lgHayairiteobbaam ibuohlm tursernuuohgteseoob srk spsrirt1 mdvoho'eI nmpiihi ainuetere susutpa .lwc dsa t t,iiorgoguhfecae r tcslhslayhn eseaftaeo peelsantnthu e,nwati Tetees ecfh ai ofCteb seisn eto potb hyli'rCtirbsx oaego'sbttamt u?Mingfh.e ev dac cfp c om hahh t enm t.esg f ut t oilso uhao ... A wo

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
