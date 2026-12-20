# rcrack

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-37AF3322B0171E53`
> Repository: TeamItaly/TeamItalyCTF-2022
> Original path: EllipticPizza/checker/rcrack.py
> Source: https://github.com/TeamItaly/TeamItalyCTF-2022/blob/56f6d1c2a951132080269782c451692150518d44/EllipticPizza/checker/rcrack.py
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** TeamItalyCTF 2022
**Difficulty:** 

## Description

#This particular method was adapted from https://www.schutzwerk.com/en/43/posts/attacking_a_random_number_generator/

## Concept

#This particular method was adapted from https://www.schutzwerk.com/en/43/posts/attacking_a_random_number_generator/

## Objective

Use the documented rcrack script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- rcrack
- miscellaneous
- Python

## Tools

python, radare2, z3

## Phases

### analysis: Review the documented script

#This particular method was adapted from https://www.schutzwerk.com/en/43/posts/attacking_a_random_number_generator/

**Expected:** The script's inputs and assumptions match the target.

### exploitation: rcrack

Run the documented rcrack script with challenge-specific values.

```python
from z3 import *
from random import Random
from itertools import count
from time import time
import logging

logging.basicConfig(format='STT> %(message)s')
logger = logging.getLogger()
logger.setLevel(logging.DEBUG)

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
        logger.debug('Solving...')
        start = time()
        self.solver.check()
        model = self.solver.model()
        end = time()
        logger.debug(f'Solved! (in {round(end-start,3)}s)')

        # print(model)
        # print(self.MT)

        #Compute best guess for state
        state = list(map(lambda x: model[x].as_long(), self.MT))
        result_state = (3, tuple(state+[self.index]), None)
        r = Random()
        r.setstate(result_state)
        return r

def test():
    '''
        This test tries to clone Python random's internal state, given partial output from getrandbits
    '''

    r1 = Random()
    ut = Untwister()
    for _ in range(1337):
        random_num = r1.getrandbits(16)
        #Just send stuff like "?11????0011?0110??01110????01???"
            #Where ? represents unknown bits
        ut.submit(bin(random_num)[2:] + '?'*16)

    r2 = ut.get_random()
    for _ in range(624):
        assert r1.getrandbits(32) == r2.getrandbits(32)

    logger.debug('Test passed!')

if __name__ == '__main__':
    test()
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `TeamItaly/TeamItalyCTF-2022`
- Path: `EllipticPizza/checker/rcrack.py`
- Commit: `56f6d1c2a951132080269782c451692150518d44`
- URL: https://github.com/TeamItaly/TeamItalyCTF-2022/blob/56f6d1c2a951132080269782c451692150518d44/EllipticPizza/checker/rcrack.py

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
