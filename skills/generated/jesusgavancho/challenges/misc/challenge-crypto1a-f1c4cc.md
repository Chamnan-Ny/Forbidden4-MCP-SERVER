---
id: challenge-crypto1a-f1c4cc
name: crypto1a
description: Original String: Best option here seemed ceaser cipher, but because of all the symbols it fucked up, so instead I tried some online tools to check what else it could be, which led me to "Keyboard Change". Keyboard Change Result (Dvorak -> QWERTY): Now I need some manual Changes to make it prettier, so I changed the following: I also switched the lower and upper cases. Manually Modified String: And so here I knew the password to crypto1a.zip was 'dvorakdvorakdvorak'. unzipping the file revealed the flag!
category: misc
triggers: [crypto1a, general, cct 2019]
tools: [file]
artifacts: [.zip]
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: jesusgavancho-writeups-e93abd28f33d
source_type: challenge
version: 1.0.0
level: technique
depends_on: [misc-category-overview]
references: [skill:misc-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# crypto1a

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-writeups-e93abd28f33d.json` (`TECH-6644A8D6E2849A91`)
**Source validation:** `imported`

## When to use

- crypto1a
- general
- Cct 2019

## Steps

### 1. Solution

Original String: Best option here seemed ceaser cipher, but because of all the symbols it fucked up, so instead I tried some online tools to check what else it could be, which led me to "Keyboard Change". Keyboard Change Result (Dvorak -> QWERTY): Now I need some manual Changes to make it prettier, so I changed the following: I also switched the lower and upper cases. Manually Modified String: And so here I knew the password to crypto1a.zip was 'dvorakdvorakdvorak'. unzipping the file revealed t Documented artifact: aN EASY TECHNIQUE FOR SOLVING cAESAR SUBSTITUTION CIPHERS WILL ONLY GET YOU SO FAR BECAUSE OF PUNCTUATION SYMBOLS> sTILL bUT CAN YOU FIGURE OUT THE KEY WHICH HAPPENS TO BE THE NAME OF THE 'LAYOUT' WHICH CREATED THIS> aCTUALLY

**Expected:** Ab .aof y.jdbc'g. urp ornkcbi Ja.oap ogxoycygycrb jcld.po ,cnn rbnf i.y frg or uap x.jago. ru lgbjygaycrb ofmxrnov Oycnnw cy odrgne i.y frg jnro. .brgid yr ucigp. rgy yd. p.oyv Xgy jab frg ucigp. rgy yd. t.f ,dcjd dall.bo yr x. yd. bam. ru yd. _nafrgy_ ,dcjd jp.ay.e ydcov Ajygannfw frg dae x.yy.p .by.p cy ydpcj. hgoy yr x. oau. (ann nr,.p[jao. cu frg ln.ao.)v ... An easy technique for solving Caesar substitution ciphers will only get you so far because of punctuation symbols. Still, it should ge

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
