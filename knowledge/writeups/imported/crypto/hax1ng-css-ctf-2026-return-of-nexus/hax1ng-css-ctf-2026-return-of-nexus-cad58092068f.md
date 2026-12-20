# Chrono II

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-4191F8C15CFAA231`
> Repository: hax1ng/css-ctf-2026-return-of-nexus
> Original path: crypto/chrono-ii/README.md
> Source: https://github.com/hax1ng/css-ctf-2026-return-of-nexus/blob/7cbcbb44022c3743af5d20968d431f7a55caf583/crypto/chrono-ii/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `classical_ciphers`
**Platform:** Unknown
**Difficulty:** 

## Description

The sequel to Chrono I. This time there is no static ciphertext — only a live service that keeps re-encrypting the flag: The web UI streams a feed and exposes /capture.json, which returns a rolling log of 60 UTC-timestamped ciphertexts (one per second), each a 40-character string of the same shape as the flag, e.g.: The same flag is encrypted differently every second — the cipher is keyed by time.

## Concept

Reproduce the documented solution for Chrono II and recover the flag.

## Objective

Reproduce the documented solution for Chrono II and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 3/3 snippets parsed; none executed.

## Indicators

- Exploitation
- Exploitation (command 2)
- Exploitation (command 3)
- Flag

## Tools

python

## Phases

### exploitation: Exploitation

The recovery is in solve.py, which derives the wheel from the captures rather than hard-coding the flag. Step 1 — recover the wheel from the known prefix. For each row, align the known prefix CSSCTF against ciphertext positions 0–5. Position i at tick t pins slot (t + 43·i) mod 77 to the observed shift cipher[i] - plain[i] (mod 26): The assert inside the loop is what proves the model: the same slot, reached from different rows, always yields the same shift. Step 2 — decrypt every row. Walk each

```python
PERIOD, STEP, KNOWN_PREFIX = 77, 43, 'CSSCTF'
base = epoch(train[0]['timestamp'])
wheel = {}
for row in train:
    tick = epoch(row['timestamp']) - base
    for index, plain in enumerate(KNOWN_PREFIX):
        slot = (tick + STEP * index) % PERIOD
        shift = (ord(row['ciphertext'][index]) - ord(plain)) % 26
        assert slot not in wheel or wheel[slot] == shift   # consistency check
        wheel[slot] = shift
assert len(wheel) == PERIOD      # all 77 slots recovered
```

### exploitation: Exploitation (command 2)

The recovery is in solve.py, which derives the wheel from the captures rather than hard-coding the flag. Step 1 — recover the wheel from the known prefix. For each row, align the known prefix CSSCTF against ciphertext positions 0–5. Position i at tick t pins slot (t + 43·i) mod 77 to the observed shift cipher[i] - plain[i] (mod 26): The assert inside the loop is what proves the model: the same slot, reached from different rows, always yields the same shift. Step 2 — decrypt every row. Walk each

```python
def decrypt(row):
    tick = epoch(row['timestamp']) - base
    index, result = 0, []
    for cipher in row['ciphertext']:
        slot = wheel[(tick + STEP * index) % PERIOD]
        if cipher.isupper():   result.append(chr((ord(cipher)-65-slot) % 26 + 65)); index += 1
        elif cipher.islower(): result.append(chr((ord(cipher)-97-slot) % 26 + 97)); index += 1
        elif cipher.isdigit(): result.append(str((int(cipher)-slot) % 10));          index += 1
        else:                  result.append(cipher)   # brace/underscore, no advance
    return ''.join(result)
```

### exploitation: Exploitation (command 3)

The recovery is in solve.py, which derives the wheel from the captures rather than hard-coding the flag. Step 1 — recover the wheel from the known prefix. For each row, align the known prefix CSSCTF against ciphertext positions 0–5. Position i at tick t pins slot (t + 43·i) mod 77 to the observed shift cipher[i] - plain[i] (mod 26): The assert inside the loop is what proves the model: the same slot, reached from different rows, always yields the same shift. Step 2 — decrypt every row. Walk each

```bash
python3 solve.py
Recovered 77 wheel slots; 60 training and 60 validation records agree.
```

### flag_recovery: Flag

Perform the documented Flag step.

Documented artifact:

## Lessons Learned

- A time-varying cipher is not automatically strong: if the plaintext is fixed and partly known, each timestamped sample leaks key material, and enough samples reconstruct the whole key schedule.
- The known flag prefix across consecutive ticks sweeps the full 77-slot wheel — one 60-second capture is sufficient; the second capture is only to prove absolute-time alignment.
- Period 77 and step 43 are coprime, so stepping by 43 visits every slot — that is exactly why a short known prefix covers the entire wheel.

## Source

- Repository: `hax1ng/css-ctf-2026-return-of-nexus`
- Path: `crypto/chrono-ii/README.md`
- Commit: `7cbcbb44022c3743af5d20968d431f7a55caf583`
- URL: https://github.com/hax1ng/css-ctf-2026-return-of-nexus/blob/7cbcbb44022c3743af5d20968d431f7a55caf583/crypto/chrono-ii/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
