# Mathgame (PPC, 714p, 9 solved)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-0068643FFA7316B8`
> Repository: p4-team/ctf
> Original path: 2018-03-10-n1ctf/ppc_mathgame/README.md
> Source: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2018-03-10-n1ctf/ppc_mathgame/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** 2018 03 10 N 1 CTF
**Difficulty:** 

## Description

Public 2018 03 10 n 1 ctf write-up for Mathgame (PPC, 714p, 9 solved).

## Concept

Public 2018 03 10 n 1 ctf write-up for Mathgame (PPC, 714p, 9 solved).

## Objective

Reproduce the documented solution for Mathgame (PPC, 714p, 9 solved) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2

## Tools

netcat, python, gmpy2

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

Documented artifact:
=================================================================================
                                Question Five
=================================================================================

                                      A
------------------------------------------------------------------------------

|1328790233|2084499161|0696287693|1660138603|1157298553|2588563183|2357964443|
------------------------------------------------------------------------------
|3726747287|1521033083|3839283769|1661498821|1898692387|3135736403|1658923543|
------------------------------------------------------------------------------
|2326824881|2777671103|3099882481|2279475533|1765911347|2687755193|0339175751|
------------------------------------------------------------------------------
|1490623237|2618039657|1878850373|2081800027|1659998141|0532226311|1513689113|
------------------------------------------------------------------------------
|2003621209|3193816697|2664061769|3118907131|1743603311|1892309323|2909118241|
------------------------------------------------------------------------------
|2090511169|2726139389|2928378703|1563046193|2501788909|3227850023|3516251579|

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```python
import hashlib
import itertools
import re
import string
from gmpy2 import is_prime

import numpy

from crypto_commons.generic import get_primes, factor_p
from crypto_commons.netcat.netcat_commons import nc, receive_until_match, send, interactive

def PoW(challenge):
    data = re.findall('"(.*?)"', challenge)
    prefix = data[0]
    result = data[1]
    for s in itertools.product(string.printable, repeat=4):
        st = "".join(s)
        if hashlib.sha256(prefix + st).hexdigest().startswith(result):
            return st
    return "dupa"

def parse_data(question_data):
    numbers = re.findall('\d+', question_data)
    numbers = map(int, numbers[:-4])

    def chunks(l, n):
        """Yield successive n-sized chunks from l."""
        for i in range(0, len(l), n):
            yield l[i:i + n]

    def find_match(a, b):
        for x1, x2 in enumerate(a):
            for y1, y2 in enumerate(b):
                if x2 == y2:
                    return (x1, y1)
        return None

    DIRECTIONS = {
        0: "UP",
        1: "RIGHT",
        2: "DOWN",
        3: "LEFT"
    }

    sides = chunks(numbers, len(numbers) / 6)

    class Face():

        def __init__(self, cubes):
            print("CONSTRUCTOR")
            self.cubes = list(reversed(list(chunks(cubes, 7))))
            self.hashes = []

            self.position = -1
            self.calculate_hashes()

        def calculate_hashes(self):
            self.hashes = []

            hash_up = 0
            for i in range(7):
                hash_up ^= self.cubes[0][i]

            hash_right = 0
            for i in range(7):
                hash_right ^= self.cubes[i][6]

            hash_down = 0
            for i in range(7):
                hash_down ^= self.cubes[6][i]

            hash_left = 0
            for i in range(7):
                hash_left ^= self.cubes[i][0]

            self.hashes.append(hash_up)
            self.hashes.append(hash_right)
            self.hashes.append(hash_down)
            self.hashes.append(hash_left)

        def turn_clockwise(self):
            print("Turn")
            length = len(self.cubes) - 1

            for i in range(length / 2):
                for j in range(i, length - i):
                    tmp = self.cubes[i][j]

                    self.cubes[i][j] = self.cubes[length - j][i]
                    self.cubes[length - j][i] = self.cubes[length - i][length - j]
                    self.cubes[length - i][length - j] = self.cubes[j][length - i]
                    self.cubes[j][length - i] = tmp

            self.calculate_hashes()

        def print_face(self):
            for i in range(len(self.cubes)):
                print(' '.join([str(x) for x in self.cubes[i]]))
            print()

    faces = []
    for side in sides:
        f = Face(side)
        faces.append(f)

    A = faces[0]
    SIDES = [None] * 4
    TOP = None

    for f in faces[1:]:
        print("new face")
        try:
            a_pos, f_pos = find_match(A.hashes, f.hashes)
            print(DIRECTIONS[a_pos], DIRECTIONS[f_pos])

            SIDES[a_pos] = f

            while a_pos != (f_pos + 2) % 4:
                f.turn_clockwise()
                a_pos, f_pos = find_match(A.hashes, f.hashes)
                print(DIRECTIONS[a_pos], DIRECTIONS[f_pos])

        except TypeError:
            print("bee")
            TOP = f

    # align top
    UP_POS, TOP_pos = find_match(SIDES[0].hashes, TOP.hashes)
    print(DIRECTIONS[UP_POS], DIRECTIONS[TOP_pos])

    while UP_POS != (TOP_pos + 2) % 4:
        TOP.turn_clockwise()
        UP_POS, TOP_pos = find_match(SIDES[0].hashes, TOP.hashes)
        print(DIRECTIONS[UP_POS], DIRECTIONS[TOP_pos])

    cubes = {}

    # process bottom
    BOTTOM = A
    print("Bottom")
    for i in range(7):
        for j in range(7):
            x = i
            y = j
            z = 0

            if (x, y, z) in cubes:
                assert cubes[(x, y, z)] == BOTTOM.cubes[j][i]
            cubes[(x, y, z)] = BOTTOM.cubes[j][i]

    ############################################################

    BACK = SIDES[0]
    print("Front")
    for i in range(7):
        for j in range(7):
            x = i
            y = 0
            z = 6 - j

            if (x, y, z) in cubes:
                assert cubes[(x, y, z)] == BACK.cubes[j][i]
            cubes[(x, y, z)] = BACK.cubes[j][i]

    ############################################################

    RIGHT = SIDES[1]
    print("Right")
    for i in range(7):
        for j in range(7):
            x = 6
            y = j
            z = i

            if (x, y, z) in cubes:
                assert cubes[(x, y, z)] == RIGHT.cubes[j][i]
            cubes[(x, y, z)] = RIGHT.cubes[j][i]

    ############################################################

    FRONT = SIDES[2]
    print("Back")
    for i in range(7):
        for j in range(7):
            x = i
            y = 6
            z = j

            if (x, y, z) in cubes:
```

## Source

- Repository: `p4-team/ctf`
- Path: `2018-03-10-n1ctf/ppc_mathgame/README.md`
- Commit: `d7862e2c995fb04599a71f601d3fdababf52934b`
- URL: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2018-03-10-n1ctf/ppc_mathgame/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
