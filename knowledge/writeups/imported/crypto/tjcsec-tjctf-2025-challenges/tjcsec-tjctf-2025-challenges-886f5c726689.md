# randcrack

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-F0205EB0F523BF05`
> Repository: TJCSec/tjctf-2025-challenges
> Original path: crypto/pseudo-secure/solve/randcrack.py
> Source: https://github.com/TJCSec/tjctf-2025-challenges/blob/1dac2f95c76973c01d6931753334cbc63e2aeaef/crypto/pseudo-secure/solve/randcrack.py
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `xor`
**Platform:** Tjctf 2025 Challenges
**Difficulty:** 

## Description

The pip-installed version of RandCrack doesn't support predicting previous values. (at time of writing) I downloaded the latest file from https://github.com/tna0y/Python-random-module-cracker/blob/master/randcrack/randcrack.py.

## Concept

The pip-installed version of RandCrack doesn't support predicting previous values. (at time of writing) I downloaded the latest file from https://github.com/tna0y/Python-random-module-cracker/blob/master/randcrack/randcrack.py.

## Objective

Use the documented randcrack script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- randcrack
- crypto
- Python

## Tools

python, file

## Phases

### analysis: Review the documented script

The pip-installed version of RandCrack doesn't support predicting previous values. (at time of writing) I downloaded the latest file from https://github.com/tna0y/Python-random-module-cracker/blob/master/randcrack/randcrack.py.

**Expected:** The script's inputs and assumptions match the target.

### exploitation: randcrack

Run the documented randcrack script with challenge-specific values.

```python
# The pip-installed version of RandCrack doesn't support predicting previous values. (at time of writing)
# I downloaded the latest file from https://github.com/tna0y/Python-random-module-cracker/blob/master/randcrack/randcrack.py.

class RandCrack:

    def __init__(self):
        self.counter = 0
        self.mt = []
        self.state = False

    def submit(self, num):
        if self.state:
            raise ValueError("Already got enough bits")

        bits = self._to_bitarray(num)

        assert (all([x == 0 or x == 1 for x in bits]))
        self.counter += 1
        self.mt.append(self._harden_inverse(bits))
        if self.counter == 624:
            self._regen()
            self.state = True

    def _predict_32(self):
        if not self.state:
            raise ValueError("Didn't recieve enough bits to predict")

        if self.counter >= 624:
            self._regen()
        self.counter += 1

        return self._harden(self.mt[self.counter - 1])

    def predict_getrandbits(self, k):
        if not self.state:
            raise ValueError("Didn't recieve enough bits to predict")

        if k == 0:
            return 0
        words = (k - 1) // 32 + 1
        res = []
        for i in range(words):
            r = self._predict_32()
            if k = n:
            r = self.predict_getrandbits(k)
        return r

    def predict_randrange(self, start, stop=None, step=1, _int=int):
        # Adopted messy code from random.py module
        # In fact only changed _randbelow() method calls to predict_randbelow()
        istart = _int(start)
        if istart != start:
            raise ValueError("non-integer arg 1 for randrange()")
        if stop is None:
            if istart > 0:
                return self.predict_randbelow(istart)
            raise ValueError("empty range for randrange()")

        # stop argument supplied.
        istop = _int(stop)
        if istop != stop:
            raise ValueError("non-integer stop for randrange()")
        width = istop - istart
        if step == 1 and width > 0:
            return istart + self.predict_randbelow(width)
        if step == 1:
            raise ValueError("empty range for randrange() (%d,%d, %d)" % (istart, istop, width))

        # Non-unit step argument supplied.
        istep = _int(step)
        if istep != step:
            raise ValueError("non-integer step for randrange()")
        if istep > 0:
            n = (width + istep - 1) // istep
        elif istep > 5
        b = self._to_int(self._predict_32()) >> 6
        return ((a*67108864.0)+b)/9007199254740992.0

    def _to_bitarray(self, num):
        k = [int(x) for x in bin(num)[2:]]
        return [0] * (32 - len(k)) + k

    def _to_int(self, bits):
        return int("".join(str(i) for i in bits), 2)

    def _or_nums(self, a, b):
        if len(a) = 32 - shift and status == NEW:
                    work[i] = (OK, data)
                    changed = True
                elif i = 0:
            [self._predict_32() for _ in range(n)]
        else:
            [self.untwist() for _ in range(-n // 624 + 1)]
            [self._predict_32() for _ in range(624 - (-n % 624))]

if __name__ == "__main__":
    import random
    import time

    print("Testing random module cracker...")

    cracker = RandCrack()

    random.seed(time.time())

    unknown = [random.getrandbits(32) for _ in range(1000)]

    for i in range(624):
        cracker.submit(random.randint(0, 4294967294))

    # Future values after syncing
    percentage = sum([random.getrandbits(32) == cracker.predict_getrandbits(32) for x in range(1000)]) / 10
    print(f"Guessing next 32000 random bits success rate: {percentage}%")
    assert percentage == 100

    # Previous values
    cracker.offset(-1000)  # From guessing future
    cracker.offset(-624)  # From submitting
    cracker.offset(-1000)  # Back to start of unknown

    percentage = sum([unknown[i] == cracker.predict_getrandbits(32) for i in range(1000)]) / 10
    print(f"Guessing previous 32000 random bits success rate: {percentage}%")
    assert percentage == 100
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `TJCSec/tjctf-2025-challenges`
- Path: `crypto/pseudo-secure/solve/randcrack.py`
- Commit: `1dac2f95c76973c01d6931753334cbc63e2aeaef`
- URL: https://github.com/TJCSec/tjctf-2025-challenges/blob/1dac2f95c76973c01d6931753334cbc63e2aeaef/crypto/pseudo-secure/solve/randcrack.py

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
