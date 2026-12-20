# Reaction (re)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-10D5A600A1838BB8`
> Repository: justcatthefish/ctf-writeups
> Original path: 2024-11-23-Seccon-Quals13/re_reaction.md
> Source: https://github.com/justcatthefish/ctf-writeups/blob/a4f88dd9865412f41b1981fa88e5893db01e20cc/2024-11-23-Seccon-Quals13/re_reaction.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `general`
**Platform:** 2024 11 23 Seccon Quals 13
**Difficulty:** 

## Description

Public 2024 11 23 seccon quals 13 write-up for Reaction (re).

## Concept

Public 2024 11 23 seccon quals 13 write-up for Reaction (re).

## Objective

Reproduce the documented solution for Reaction (re) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2

## Tools

pwntools, gdb

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```cpp
struct Environment {
  size_t width, height;
  int maxValue;
  std::vector> data;
  std::mt19937 rng;
};

bool Environment::react(int i, int j, Attribute v) {
  int k = 0;
  std::vector> q;
  std::unordered_set m;
  q.emplace_back(i, j);
  while (!q.empty()) {
    i = q.back().first;
    j = q.back().second;
    q.pop_back();

    if (!m.contains({i, j})) {
      m.insert({i, j});
      k += 1;
      if (i > 0 && data[j][i - 1] == v)
        q.emplace_back(i - 1, j);
      if (j > 0 && data[j - 1][i] == v)
        q.emplace_back(i, j - 1);
      if (i  3) return false;
  if (input[1] == 0) {
    if (input[0] >= height) return false;
    for (int i = 0; i = height) return false;
    for (int i = 0; i = height - 1) return false;
    for (int i = 0; i = height - 1) return false;
    for (int i = 0; i = 0; --j) {
      for (int i = 0; i maxValue maxValue = value; // goal: maxValue > 13
  return true;
}
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```py
from pwn import *

orders = [1,2,3,4,2,4,1,3]
# blob = bytearray([])
#blob = open('blob.bin', 'wb')

r = None
r = remote('reaction.seccon.games', 5000)

dbg = open('dbg.bin', 'wb')

# https://github.com/tliston/mt19937/blob/main/mt19937.py
class mt19937():
    u, d = 11, 0xFFFFFFFF
    s, b = 7, 0x9D2C5680
    t, c = 15, 0xEFC60000
    l = 18
    n = 624

    def my_int32(self, x):
        return(x & 0xFFFFFFFF)

    def __init__(self, seed):
        w = 32
        r = 31
        f = 1812433253
        self.m = 397
        self.a = 0x9908B0DF
        self.MT = [0] * self.n
        self.index = self.n + 1
        self.lower_mask = (1 > (w - 2))) + i))

    def extract_number(self):
        if self.index >= self.n:
            self.twist()
            self.index = 0
        y = self.MT[self.index]
        y = y ^ ((y >> self.u) & self.d)
        y = y ^ ((y > self.l)
        self.index += 1
        return self.my_int32(y)

    def twist(self):
        for i in range(0, self.n):
            x = (self.MT[i] & self.upper_mask) + (self.MT[(i + 1) % self.n] & self.lower_mask)
            xA = x >> 1
            if(x % 2) != 0:
                xA = xA ^ self.a
            self.MT[i] = self.MT[(i + self.m) % self.n] ^ xA

def mapr(x):
    y = x & 3
    if y == 2:
        return 3
    if y >= 3:
        return 4
    return 1 - ((y == 0) - 1)

mt = mt19937(0xcc540200)
# mt = mt19937(0xf6400000)

stage = 'build1'
stagen = 0

while stage != 'end':
    mt.extract_number()
    values = [mapr(mt.extract_number()) for _ in range(2)]

    #values = r.recv(2)
    #print(values, values_g)

    cmd = [0,0]
    print(stage, stagen)

    if stage == 'build1' and values == [1, 2]:
        cmd = [13, 0]
        stagen += 1
        if stagen == 14//2:
            stage = 'build2'
            stagen = 0
    elif stage == 'build2' and values == [1, 2]:
        cmd = [12, 0]
        stagen += 1
        if stagen == 14//2:
            stage = 'build3'
            stagen = 0
    elif stage == 'build3' and values == [1, 2]:
        cmd = [11, 0]
        stagen += 1
        if stagen == 14//2:
            stage = 'build4_prep'
            stagen = 0
    elif stage == 'build4_prep' and values == [3, 3]:
        cmd = [9, 1]
        stage = 'build4'
        stagen = 0
    elif stage == 'build4' and values == [1, 2]:
        cmd = [10, 0]
        stagen += 1
        if stagen == 14//2-1:
            stage = 'build5'
            stagen = 0
    elif stage == 'build5' and values == [3, 2]:
        cmd = [9, 1]
        stage = 'build5_2'
    elif stage == 'build5_2' and values == [3, 3]:
        cmd = [9, 0]
        stagen += 1
        if stagen == 2:
            stage = 'end'

    elif values[0] == values[1]:
        idx = orders.index(values[0])
        cmd = [idx, 0]
    else:
        for i in range(len(orders) - 1):
            if orders[i] == values[0] and orders[i+1] == values[1]:
                cmd = [i, 1]
            elif orders[i] == values[1] and orders[i+1] == values[0]:
                cmd = [i, 3]
    #print(cmd)
    if r:
        r.send(bytes(cmd))

    dbg.write(bytes(cmd))

r.send(bytes([10, 10]))
r.interactive()
```

## Source

- Repository: `justcatthefish/ctf-writeups`
- Path: `2024-11-23-Seccon-Quals13/re_reaction.md`
- Commit: `a4f88dd9865412f41b1981fa88e5893db01e20cc`
- URL: https://github.com/justcatthefish/ctf-writeups/blob/a4f88dd9865412f41b1981fa88e5893db01e20cc/2024-11-23-Seccon-Quals13/re_reaction.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
