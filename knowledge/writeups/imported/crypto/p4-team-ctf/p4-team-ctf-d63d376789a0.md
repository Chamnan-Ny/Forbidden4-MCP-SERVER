# LED (crypto, 19 solved, 315p)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-3C6FFBE1715A310D`
> Repository: p4-team/ctf
> Original path: 2018-07-28-code-blue-quals/crypto_LED/README.md
> Source: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2018-07-28-code-blue-quals/crypto_LED/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** 2018 07 28 Code Blue Quals
**Difficulty:** 

## Description

I analyzed function Lazy_LED_enc with parameter rounds set to 1 . This function receives also password and key in nibbles list in an arguments. I discovered that if you remove last step from this function which is a random permutation: there are sets that every 4 nibbles in the key are responsible for other 4 nibbles in the output in constant place without changing the rest of key. Here is a map which nibbles in key are responsible for which nibbles in the output of function Lazy_LED_enc when the last permutation is removed: for example if some nibbles in key at positions 0,5,10,15 change, the output will change only at postions 0, 4, 8, 12 as long as password is the same. You can easily bru

## Concept

I analyzed function Lazy_LED_enc with parameter rounds set to 1 . This function receives also password and key in nibbles list in an arguments. I discovered that if you remove last step from this function which is a random permutation: there are sets that every 4 nibbles in the key are responsible for other 4 nibbles in the output in constant place without changing the rest of key. Here is a map which nibbles in key are responsible for which nibbles in the output of function Lazy_LED_enc when the last permutation is removed: for example if some nibbles in key at positions 0,5,10,15 change, the output will change only at postions 0, 4, 8, 12 as long as password is the same. You can easily bru

## Objective

Reproduce the documented solution for LED (crypto, 19 solved, 315p) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- step 1
- step 1 (command 2)

## Tools

python

## Phases

### analysis: step 1

I analyzed function Lazy_LED_enc with parameter rounds set to 1 . This function receives also password and key in nibbles list in an arguments. I discovered that if you remove last step from this function which is a random permutation: there are sets that every 4 nibbles in the key are responsible for other 4 nibbles in the output in constant place without changing the rest of key. Here is a map which nibbles in key are responsible for which nibbles in the output of function Lazy_LED_enc when th

```python
ret2 = ""
  for i in range(16):
    ret2 += ret[ sbox_lazy[i] ] # Now it's safe!
```

**Expected:** output in constant place without changing the rest of key.

### analysis: step 1 (command 2)

I analyzed function Lazy_LED_enc with parameter rounds set to 1 . This function receives also password and key in nibbles list in an arguments. I discovered that if you remove last step from this function which is a random permutation: there are sets that every 4 nibbles in the key are responsible for other 4 nibbles in the output in constant place without changing the rest of key. Here is a map which nibbles in key are responsible for which nibbles in the output of function Lazy_LED_enc when th

Documented artifact:
0, 5, 10, 15  ->  0, 4, 8, 12
1, 6, 11, 12  ->  1, 5, 9, 13
2, 7, 8, 13   ->  2, 6, 10, 14
3, 4, 9, 14   -> 3, 7, 11, 15

**Expected:** output in constant place without changing the rest of key.

## Source

- Repository: `p4-team/ctf`
- Path: `2018-07-28-code-blue-quals/crypto_LED/README.md`
- Commit: `d7862e2c995fb04599a71f601d3fdababf52934b`
- URL: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2018-07-28-code-blue-quals/crypto_LED/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
