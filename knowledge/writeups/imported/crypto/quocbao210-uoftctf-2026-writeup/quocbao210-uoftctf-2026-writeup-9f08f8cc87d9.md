# Gambler's Fallacy — Write up (405 solves)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-0490966A2E96A4F4`
> Repository: quocbao210/UofTCTF-2026-WriteUp
> Original path: UofTCTF/Crypto/Gambler's Fallacy/WRITEUP.md
> Source: https://github.com/quocbao210/UofTCTF-2026-WriteUp/blob/2fa6a29f1e60a85bdb174d9b7f10e5648166675d/UofTCTF/Crypto/Gambler's%20Fallacy/WRITEUP.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `xor`
**Platform:** UofTCTF
**Difficulty:** 

## Description

This looks like a “provably fair” dice site (inspired by primedice): The server generates a secret server_seed. You choose a client_seed. A nonce increments each roll. A hash/HMAC combines these into a roll. The game *pretends* the roll is cryptographically unpredictable, so you’d think the only way to win is “gambling” (streaks, luck, *gambler’s fallacy*, etc.). The real hidden weakness is that the “secret” server_seed is: 1) generated with Python’s random (Mersenne Twister, MT19937), not a cryptographic RNG, and 2) printed to you after every roll (Server-Seed: ...), leaking the RNG output. MT19937 can be fully reconstructed from 624 observed 32‑bit outputs. Once reconstructed, you can predict all future server_seed values and therefore predict/control future rolls.

## Concept

This looks like a “provably fair” dice site (inspired by primedice): The server generates a secret server_seed. You choose a client_seed. A nonce increments each roll. A hash/HMAC combines these into a roll. The game *pretends* the roll is cryptographically unpredictable, so you’d think the only way to win is “gambling” (streaks, luck, *gambler’s fallacy*, etc.). The real hidden weakness is that the “secret” server_seed is: 1) generated with Python’s random (Mersenne Twister, MT19937), not a cryptographic RNG, and 2) printed to you after every roll (Server-Seed: ...), leaking the RNG output. MT19937 can be fully reconstructed from 624 observed 32‑bit outputs. Once reconstructed, you can predict all future server_seed values and therefore predict/control future rolls.

## Objective

Reproduce the documented solution for Gambler's Fallacy — Write up (405 solves) and recover the flag.

## Prerequisites

- Install: python3 -m pip install pwntools

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Step 0: Connect and observe
- Step 1: Farm 624 leaked `Server-Seed` values
- Step 3: Predict the next `server_seed` and sanity-check
- Step 4: Use the prediction to force a huge win

## Tools

netcat, python, pwntools

## Phases

### analysis: Step 0: Connect and observe

Connect: You start with $800. The shop sells the flag for $10000, so you must grow your balance.

```bash
nc {target_ip} 5000
```

### analysis: Step 1: Farm 624 leaked `Server-Seed` values

Use option b) gamble, then choose: Wager: 1 (minimum is balance/800, so initially it’s 1) Number of games: 624 Greed: 98 (high chance to win, low-risk) Each line looks like: Record all 624 Server-Seed integers in order.

**Expected:** Game 00000: Roll: 60, Reward: ..., Nonce: 0, Client-Seed: ..., Server-Seed: 3677090077

### analysis: Step 3: Predict the next `server_seed` and sanity-check

With your local clone, compute: Place a single cheap bet (1 game) and confirm the server prints the same Server-Seed. If it matches, your clone is synced.

```python
next_seed = predictor.getrandbits(32)
```

### exploitation: Step 4: Use the prediction to force a huge win

Now you can predict the *next* server_seed before betting. Because the roll is computed as: and you’re allowed to choose client_seed, you can brute-force a client_seed that makes the next roll very small (e.g. <= 2). Why this matters: The payout multiplier is (100-1)/greed = 99/greed. Smaller greed → bigger multiplier. If you can guarantee roll <= 2, you can set greed = 2 and win ~49.5× your wager. So: 1) Predict upcoming server_seed. 2) Search for a client_seed giving a tiny roll at the upcomin

Documented artifact:
roll = f(server_seed, client_seed, nonce)

### exploitation: Automated solve script

This folder includes solve.py, which does the full exploit end-to-end: Collects 624 Server-Seed values Untempers them and clones MT19937 Predicts the next server_seed and verifies sync Brute-forces a client_seed to get a low roll Bets all-in and buys the flag Run: If you don’t have pwntools installed, install it with:

```bash
python3 solve.py
```

### exploitation: Automated solve script (command 2)

This folder includes solve.py, which does the full exploit end-to-end: Collects 624 Server-Seed values Untempers them and clones MT19937 Predicts the next server_seed and verifies sync Brute-forces a client_seed to get a low roll Bets all-in and buys the flag Run: If you don’t have pwntools installed, install it with:

```bash
python3 -m pip install pwntools
```

## Lessons Learned

- MT19937 is not cryptographically secure: observing enough outputs lets you predict all future outputs.
- Never use non-crypto RNG for secrets (keys, seeds, tokens).
- Never leak your secret: <REDACTED_SECRET> Server-Seed defeats the whole point of “provably fair”.
- Even if you use strong primitives (HMAC-SHA256), using them with predictable/leaked keys breaks security.

## Source

- Repository: `quocbao210/UofTCTF-2026-WriteUp`
- Path: `UofTCTF/Crypto/Gambler's Fallacy/WRITEUP.md`
- Commit: `2fa6a29f1e60a85bdb174d9b7f10e5648166675d`
- URL: https://github.com/quocbao210/UofTCTF-2026-WriteUp/blob/2fa6a29f1e60a85bdb174d9b7f10e5648166675d/UofTCTF/Crypto/Gambler's%20Fallacy/WRITEUP.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
