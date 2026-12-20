# IT'S ME, BURHAN!

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-8AF38C722CFA4309`
> Repository: kristoferUA/COMPFEST-CTF-2026-writeups
> Original path: COMPFEST18-BurhanQuest-writeup/README.md
> Source: https://github.com/kristoferUA/COMPFEST-CTF-2026-writeups/blob/6bc274fb4c306748a7500b39713e5304ea8d579e/COMPFEST18-BurhanQuest-writeup/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

At first the JAR looks like a simple menu program. Frieren can see the profile, list quests, complete quests, export data, and read an archive sigil. Burhan has an additional admin menu with option 13: The local JAR does not contain the real flag. The archive content is taken from the remote environment, then transformed with a per-run operation chain. Because of that, hardcoding anything from the local run gives only a fake/dev value. The interesting parts are:

## Concept

At first the JAR looks like a simple menu program. Frieren can see the profile, list quests, complete quests, export data, and read an archive sigil. Burhan has an additional admin menu with option 13: The local JAR does not contain the real flag. The archive content is taken from the remote environment, then transformed with a per-run operation chain. Because of that, hardcoding anything from the local run gives only a fake/dev value. The interesting parts are:

## Objective

Reproduce the documented solution for IT'S ME, BURHAN! and recover the flag.

## Prerequisites

- Install: python -m pip install -r requirements.txt

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Challenge summary
- Reversing the password generation
- Decoding the sealed archive
- Running it

## Tools

netcat, python

## Phases

### analysis: Challenge summary

At first the JAR looks like a simple menu program. Frieren can see the profile, list quests, complete quests, export data, and read an archive sigil. Burhan has an additional admin menu with option 13: The local JAR does not contain the real flag. The archive content is taken from the remote environment, then transformed with a per-run operation chain. Because of that, hardcoding anything from the local run gives only a fake/dev value. The interesting parts are:

**Expected:** 13. Lihat Arsip Tersegel
...
profile: level + initial coins
quest list: rewards
hidden quest chain: 3 quest IDs
sigil-pertempuran: integer per completed hidden quest
sigil-arsip: hex value
sigil-ekspor: hex value
admin password: <REDACTED_SECRET> from all collected values
sealed archive: transformed flag bytes

### analysis: Reversing the password generation

The admin password is not static. It is derived from the current game state. The hidden quest chain is generated from Frieren's level and initial coins: The three quest IDs are zero-based in the algorithm, but the remote menu expects names like Q6, Q17, Q12. After each selected quest we collect a battle sigil: Between those quests we also query archive/export sigils: These values, together with level, initial coins, and the final coin total after rewards, are hashed into the admin password. The

```python
seed = sha256(i2b(level) + i2b(initial_coins))
n = first_8_bytes_as_positive_long(seed) % 4896
chain = perm_unrank(n, 18, 3)
```

**Expected:** sigil-pertempuran [Q6]: 25146
sigil-pertempuran [Q6>Q17]: 34480
sigil-pertempuran [Q6>Q17>Q12]: 32532
...
sigil-arsip
sigil-ekspor
sigil-arsip
...
level=13
initial_coins=7583
chain=[6, 17, 12]
sigil-pertempuran #1=25146
sigil-arsip #1=b85d0a8b2511
sigil-pertempuran #2=34480
sigil-ekspor=c74a418cd4d2
sigil-pertempuran #3=32532
sigil-arsip #2=9dd54338417d
admin_password=U7CLJFB4MBHPSVOQ
ops=[11, 9, 10, 8, 0, 12, 16, 14, 6]

### exploitation: Decoding the sealed archive

Burhan's option 13 prints a long hex string, not the flag directly: The same ops chain used during password derivation is reused for the archive bytes. To recover the plaintext, we apply inverse byte operations in reverse order: This gives the flag:

```python
cur = bytes.fromhex(sealed_hex)
for op in reversed(ops):
    cur = inv_byte_op(op, cur)
print(cur.decode())
```

**Expected:** ff9ec1aa51fb319b033871d8bf94d79830e1535f06cc1c2bf5b986c9c4d071c94ad3bc01ccd5674e846e270e46aef6a80e5f8b20aab11a84e7fb1cc1ece0bb69d2f302
...
<REDACTED_FLAG>

### analysis: Running it

Python 3.10 or newer is recommended. Run against the remote service: The token can also be passed through an environment variable: Offline archive decoding is supported too:

```bash
python -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
python -m pip install -r requirements.txt
```

### analysis: Running it (command 2)

Python 3.10 or newer is recommended. Run against the remote service: The token can also be passed through an environment variable: Offline archive decoding is supported too:

```bash
python solve.py \
  --host {target_ip} \
  --port 30077 \
  --token 'ctfd_your_token_here'
```

### analysis: Running it (command 3)

Python 3.10 or newer is recommended. Run against the remote service: The token can also be passed through an environment variable: Offline archive decoding is supported too:

```bash
export CTFD_TOKEN='ctfd_your_token_here'
python solve.py --host {target_ip} --port 30077
```

## Source

- Repository: `kristoferUA/COMPFEST-CTF-2026-writeups`
- Path: `COMPFEST18-BurhanQuest-writeup/README.md`
- Commit: `6bc274fb4c306748a7500b39713e5304ea8d579e`
- URL: https://github.com/kristoferUA/COMPFEST-CTF-2026-writeups/blob/6bc274fb4c306748a7500b39713e5304ea8d579e/COMPFEST18-BurhanQuest-writeup/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
