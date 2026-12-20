# Uniform

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-48C0D99CE95DF3E3`
> Repository: HeroCTF/HeroCTF_v5
> Original path: Crypto/Uniform/README.md
> Source: https://github.com/HeroCTF/HeroCTF_v5/blob/2c5d2d263493f4c2ddc581f9eb4c5e8ac1ff4af0/Crypto/Uniform/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `prng`
**Platform:** HeroCTF V 5
**Difficulty:** 

## Description

A Mersenne Twister with a twist Format : <REDACTED_FLAG> Author : yarienkiva

## Concept

A Mersenne Twister with a twist Format : <REDACTED_FLAG> Author : yarienkiva

## Objective

Reproduce the documented solution for Uniform and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write up

## Tools

python, pwntools, z3

## Phases

### analysis: Write up

TL;DR: uniform(0, 232 - 1) calls 0 + (232 - 1 - 0) * random.random() -> recover random.random() by multiplying the result with 232 - 1 from random.random() recover a>>5 and b>>6 by multiplying by 253 and taking quotient and remainder from result divided by 226 submit both a>>5 and b>>6 to symbolic mersenne untwister recover the internal state, send the next value and get the flag //TODO(alol): étoffer le WU

```py
from pwn import *
from z3 import *
from tqdm import tqdm
from random import Random
from itertools import count

SYMBOLIC_COUNTER = count()

class Untwister:
    def __init__(self):
        name = next(SYMBOLIC_COUNTER)
        self.MT = [BitVec(f'MT_{i}_{name}', 32) for i in range(624)]
        self.index = 0
        self.solver = Solver()

    #This particular method was adapted from https://www.schutzwerk.com/en/43/posts/attacking_a_random_number_generator/
    def symbolic_untamper(self, solver, y):
        name = next(SYMBOLIC_COUNTER)

        y1 = BitVec(f'<REDACTED_FLAG>', 32)
        y2 = BitVec(f'<REDACTED_FLAG>' , 32)
        y3 = BitVec(f'<REDACTED_FLAG>', 32)
        y4 = BitVec(f'<REDACTED_FLAG>', 32)

        equations = [
            y2 == y1 ^ (LShR(y1, 11)),
            y3 == y2 ^ ((y2 = 624:
            name = next(SYMBOLIC_COUNTER)
            next_mt = self.symbolic_twist(self.MT)
            self.MT = [BitVec(f'MT_{i}_{name}', 32) for i in range(624)]
            for i in range(624):
                self.solver.add(self.MT[i] == next_mt[i])
            self.index = 0

        symbolic_guess = self.get_symbolic(guess)
        symbolic_guess = self.symbolic_untamper(self.solver, symbolic_guess)
        self.solver.add(self.MT[self.index] == symbolic_guess)
        self.index += 1

    def get_random(self):
        '''
            This will give you a random.Random() instance with the cloned state.
        '''
        print('Solving...')
        self.solver.check()
        model = self.solver.model()
        print(f'Solved!')

        #Compute best guess for state
        state = list(map(lambda x: model[x].as_long(), self.MT))
        result_state = (3, tuple(state+[self.index]), None)
        r = Random()
        r.setstate(result_state)
        return r

r = process(['python3', 'main.py'])

ut = Untwister()

for l in tqdm(range(624)):
    guess = float(r.recvline())
    guess = guess / (2**32 - 1)
    guess = guess * 9007199254740992 # 2**53
    assert guess.is_integer(), f"Failed for guess ({guess})"

    a, b  = divmod(guess, 67108864)  # 2**26
    assert a.is_integer(), f"Failed for a ({a})"
    assert b.is_integer(), f"Failed for b ({b})"

    a, b = int(a), int(b)

    ut.submit((format(a, 'b') + '?' * 5).zfill(32))
    ut.submit((format(b, 'b') + '?' * 6).zfill(32))

rand  = ut.get_random()
guess = rand.uniform(0, 2**32 - 1)
r.sendline(str(guess).encode())
print(r.recvlineS())
```

## Source

- Repository: `HeroCTF/HeroCTF_v5`
- Path: `Crypto/Uniform/README.md`
- Commit: `2c5d2d263493f4c2ddc581f9eb4c5e8ac1ff4af0`
- URL: https://github.com/HeroCTF/HeroCTF_v5/blob/2c5d2d263493f4c2ddc581f9eb4c5e8ac1ff4af0/Crypto/Uniform/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
