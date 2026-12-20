---
id: challenge-refill-on-soup-crypto-c50e9f
name: Refill on Soup (crypto)
description: How could we have missed this?? There were TWO word searches stuck together that the DEADFACE courier dropped. We’ve already solved the first one, but maybe solving this second word search will help us uncover the secret message they’re trying to covertly relay to the other members of DEADFACE. Hopefully, THIS will tell us how they plan to execute their next move. Submit the flag as <REDACTED_FLAG> (e.g., <REDACTED_FLAG>) You are given a word search puzzle to solve
category: crypto
triggers: [refill on soup crypto, classical_ciphers, 2023 deadface ctf, refill, soup, crypto]
tools: []
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: joannebiltz-ctf-writeups-88b92722bd16
source_type: challenge
version: 1.0.0
level: technique
depends_on: [crypto-category-overview]
references: [skill:crypto-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
optional_tools: [dcode]
---
# Refill on Soup (crypto)

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `joannebiltz-ctf-writeups-88b92722bd16.json` (`TECH-68A83907D760C856`)
**Source validation:** `imported`

## When to use

- Refill on Soup (crypto)
- classical_ciphers
- 2023 Deadface CTF

## Steps

### 1. Solution

Solve the word search and you get the leftover letters: . NVAVAOLSHZASP UL MVYAOLMS HNHUZDLY AOHANVL ZPUZPKL AOLIYHJ RLAZZAVW NQWKDDEV WZLZTJNTH XSKEADVUC BVTR KLHSW EEBGBDTH HZAOLFMSFHJYVZZ Use Vignere cipher to decode text: GOTOTHELASTLI NE FORTHEFL AGANSWER THATGOE SINSIDE THEBRAC KETSSTOP GJPDWWXO PSESMCGMA QLDXTWONV UOMK DEALP XXUZUWMA ASTHEYFLYACROSS Reformatted GOTO THE LAST LINE FOR THE FLAG ANSWER THAT GOES INSIDE THE BRACKETS STOP ASTHEYFLYACROSS

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
