# Drow number guessing (game/crypto, 60p, 12 solved)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-B1066546950F7C7E`
> Repository: p4-team/ctf
> Original path: 2019-11-14-dragon-finals/drow_number/README.md
> Source: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2019-11-14-dragon-finals/drow_number/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `prng`
**Platform:** 2019 11 14 Dragon Finals
**Difficulty:** 

## Description

Public 2019 11 14 dragon finals write-up for Drow number guessing (game/crypto, 60p, 12 solved).

## Concept

Public 2019 11 14 dragon finals write-up for Drow number guessing (game/crypto, 60p, 12 solved).

## Objective

Reproduce the documented solution for Drow number guessing (game/crypto, 60p, 12 solved) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Tools

python

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```python
self.seed = bytearray(os.urandom(32))

  def gen_number(self, player):
    n = 146410935049
    for v in self.seed[:16]:
      n = (n + v * 186577649851) % 257084507917
    n = (n ^ (int(time.time()) * 117865751629)) % 257084507917
    for v in self.seed[16:]:
      n = (n + v * 186577649851) % 257084507917
    n = (n + player.id * 117865751629) % 257084507917
    return n % 10000000000
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

Documented artifact:
for v in self.seed[:16]:
  n = (n + v * 186577649851) % 257084507917

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

```python
def gen_number(time_const, player_id_const):
    n1 = (sum(seed[:16]) * prime1 + n) % prime2
    n2 = (n1 ^ time_const) % prime2
    n3 = (sum(seed[16:]) * prime1 + n2) % prime2
    n4 = (n3 + player_id_const) % prime2
    return n4 % 10000000000
```

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

```python
def recover_seed_sums(result, time_const, player_id_const):
    for sum1 in range(4096):
        for sum2 in range(4096):
            if get_number(sum1, sum2, time_const, player_id_const) == result:
                return sum1, sum2
```

### exploitation: Documented command 5

Run the documented command 5 and inspect its output.

```python
def get_number(sum1, sum2, time_const, player_id_const):
    n1 = (sum1 * prime1 + n) % prime2
    n2 = (n1 ^ time_const) % prime2
    n3 = (sum2 * prime1 + n2) % prime2
    n4 = (n3 + player_id_const) % prime2
    return n4 % 10000000000
```

## Source

- Repository: `p4-team/ctf`
- Path: `2019-11-14-dragon-finals/drow_number/README.md`
- Commit: `d7862e2c995fb04599a71f601d3fdababf52934b`
- URL: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2019-11-14-dragon-finals/drow_number/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
