# Solution for Probability

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-02CF2A82BCAFE4B0`
> Repository: cryptohack/ctf_archive
> Original path: SEETF2022_probability/server_files/solve.ipynb
> Source: https://github.com/cryptohack/ctf_archive/blob/1782ba3da4033985a6e779c40fb188c124ed63f9/SEETF2022_probability/server_files/solve.ipynb
> License: MIT
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `general`
**Platform:** SEETF 2022 Probability
**Difficulty:** 

## Description

We know that we need at least 624 floats to crack the state. We could just hit or stand randomly, but this would be quite a waste of these early rounds (800 of 1337 is quite a lot). Using some actual probability (see Appendix below), we can use the strategy of hitting until our sum exceeds 0.5705565, and then standing. This will on average win us 77 of the first 181 rounds, at which point we will have enough floats to get our random state.

## Concept

We know that we need at least 624 floats to crack the state. We could just hit or stand randomly, but this would be quite a waste of these early rounds (800 of 1337 is quite a lot). Using some actual probability (see Appendix below), we can use the strategy of hitting until our sum exceeds 0.5705565, and then standing. This will on average win us 77 of the first 181 rounds, at which point we will have enough floats to get our random state.

## Objective

Reproduce the documented solution for Solution for Probability and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Part 1
- Part 1 (command 2)
- Part 2
- Part 2 (command 2)

## Tools

python, pwntools, z3

## Phases

### analysis: Part 1

We know that we need at least 624 floats to crack the state. We could just hit or stand randomly, but this would be quite a waste of these early rounds (800 of 1337 is quite a lot). Using some actual probability (see Appendix below), we can use the strategy of hitting until our sum exceeds 0.5705565, and then standing. This will on average win us 77 of the first 181 rounds, at which point we will have enough floats to get our random state.

```python
draws = []
def draw():
    sh.recvuntil(b'draw a [')
    n = float(sh.recvuntil(b']', True))
    draws.append(n)
    return n

r1rounds = 0
r1wins = 0

while True:
    total = draw()
    if (len(draws) >= 624):
        break

    PART1_THRESHOLD = 0.57055652829519647683
    while total = 1:
        r1wins += 1
        
    draws += dealer

r2rounds = TOTAL_ROUNDS - r1rounds
print(f'I won {r1wins} of the first {r1rounds} rounds ({r1wins*100/r1rounds:.1f}%)')
print(f'I need to win {WIN_THRESHOLD-r1wins} of the remaining {TOTAL_ROUNDS-r1rounds} rounds ({(WIN_THRESHOLD-r1wins)*100/(TOTAL_ROUNDS-r1rounds):.1f}%)')
```

### analysis: Part 1 (command 2)

We know that we need at least 624 floats to crack the state. We could just hit or stand randomly, but this would be quite a waste of these early rounds (800 of 1337 is quite a lot). Using some actual probability (see Appendix below), we can use the strategy of hitting until our sum exceeds 0.5705565, and then standing. This will on average win us 77 of the first 181 rounds, at which point we will have enough floats to get our random state.

```python
r = mtcrack_floats(draws[-624:])
print(f'MT19937 state cracked successfully.')
```

### analysis: Part 2

Ok, so now we know all future outcomes. Let's put a large number of these in an array. Now, at the beginning of each round we know there's a maximum number of cards you can hit before you go bust. As an example let's say you go bust if you hit three times. Then there are four possible ways to end this round: 1. [stand], can look at dealer's cards to see if results in a win or a loss 2. [hit,stand], can look at dealer's cards to see if results in a win or a loss 3. [hit,hit,stand], can look at de

```python
arr = draws[-1:] + [r.random() for _ in range(10000)]
```

### analysis: Part 2 (command 2)

Ok, so now we know all future outcomes. Let's put a large number of these in an array. Now, at the beginning of each round we know there's a maximum number of cards you can hit before you go bust. As an example let's say you go bust if you hit three times. Then there are four possible ways to end this round: 1. [stand], can look at dealer's cards to see if results in a win or a loss 2. [hit,stand], can look at dealer's cards to see if results in a win or a loss 3. [hit,hit,stand], can look at de

```python
# keep taking cards until you exceed n
def how_many(n, offset):
    total = 0
    while total = 1, offset

def get_edges(offset):
    total_so_far = arr[offset]
    while total_so_far = (new[0],-new[1]) else new

leaf = None
dic = { 0: (r1wins, r1rounds, (b'', None)) }
while dic:
    i = min(dic.keys())
    wins, rounds, parent = dic.pop(i)
    for code, (win, dst) in get_edges(i):
        code_bin = b'\n' * (code[0] - i) + b's\n' * code[1]
        next_state = (wins + win, rounds + 1, (code_bin, parent))
        if rounds + 1 == TOTAL_ROUNDS:
            leaf = choose(leaf, next_state)
        else:
            dic[dst] = choose(dic.get(dst), next_state)
    
print(f'We can win up to {leaf[0]} of 1337 rounds.')
assert leaf[0] >= WIN_THRESHOLD, 'Try again.'
```

### analysis: Part 2 (command 3)

Ok, so now we know all future outcomes. Let's put a large number of these in an array. Now, at the beginning of each round we know there's a maximum number of cards you can hit before you go bust. As an example let's say you go bust if you hit three times. Then there are four possible ways to end this round: 1. [stand], can look at dealer's cards to see if results in a win or a loss 2. [hit,stand], can look at dealer's cards to see if results in a win or a loss 3. [hit,hit,stand], can look at de

```python
def get_codes():
    code, parent = leaf[2]
    while parent:
        yield code
        code, parent = parent

sh.send(b''.join(c for c in list(get_codes())[::-1]))
```

## Source

- Repository: `cryptohack/ctf_archive`
- Path: `SEETF2022_probability/server_files/solve.ipynb`
- Commit: `1782ba3da4033985a6e779c40fb188c124ed63f9`
- URL: https://github.com/cryptohack/ctf_archive/blob/1782ba3da4033985a6e779c40fb188c124ed63f9/SEETF2022_probability/server_files/solve.ipynb

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
