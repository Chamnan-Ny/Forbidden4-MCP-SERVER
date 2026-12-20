# 9447ctf2014

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-3C2CF847C60CAFAF`
> Repository: pwning/public-writeup
> Original path: 9447ctf2014/reversing/blockchain/blockchain.md
> Source: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/9447ctf2014/reversing/blockchain/blockchain.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** 9447 CTF 2014
**Difficulty:** 

## Description

The supplied file was a Minecraft "region" file; having no 1337 Minecraft h4xx0rz with us, the easiest way we found to view it was to replace a similarly named file from the official Minecraft client's world-state, and simply run the client. Contained in this region file was a Redstone circuit, which would begin mutating a logical state of 343 bits upon pressing an in-game big red button. There was also a friendly signpost indicating that the state bits would be an ASCII encoding of the flag after allowing the circuit operate on the state for 10^18 time-ticks. Extracting the initial state became a matter of copying the relevant section of the game data into a .schematic file using an external editor such as MC Edit, and then extracting the relevant bits of the state using python and NBT to avoid the lengthy process of manually copying the bits out of the game. The killer observation was

## Concept

The supplied file was a Minecraft "region" file; having no 1337 Minecraft h4xx0rz with us, the easiest way we found to view it was to replace a similarly named file from the official Minecraft client's world-state, and simply run the client. Contained in this region file was a Redstone circuit, which would begin mutating a logical state of 343 bits upon pressing an in-game big red button. There was also a friendly signpost indicating that the state bits would be an ASCII encoding of the flag after allowing the circuit operate on the state for 10^18 time-ticks. Extracting the initial state became a matter of copying the relevant section of the game data into a .schematic file using an external editor such as MC Edit, and then extracting the relevant bits of the state using python and NBT to avoid the lengthy process of manually copying the bits out of the game. The killer observation was

## Objective

Reproduce the documented solution for 9447ctf2014 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2

## Tools

python, file

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```python
def rol343(x, n):
  n = n % 343
  return ((x > (343-n))) & ((1<<343)-1)

state = 0b...343 bits of initial state...
for i in xrange(10**18):
  state ^= rol343(state, 1)
print bin(state)
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```python
state = 0b...343 bits of initial state...
for i, b in enumerate(bin(10**18)[2:][::-1]):
  if b == '1': state ^= rol343(state, 2**i)
print bin(state)
```

## Source

- Repository: `pwning/public-writeup`
- Path: `9447ctf2014/reversing/blockchain/blockchain.md`
- Commit: `f335f8e27289ab8cc74a0bb76006b4c852e37af5`
- URL: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/9447ctf2014/reversing/blockchain/blockchain.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
