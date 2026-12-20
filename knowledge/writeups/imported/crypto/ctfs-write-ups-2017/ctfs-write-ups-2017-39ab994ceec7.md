# Break In 2017 - Can you break the Feligma!

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-F37FE0E1F37DEC87`
> Repository: ctfs/write-ups-2017
> Original path: breakin-ctf-2017/crypto/Can-you-break-the-Feligma!/README.md
> Source: https://github.com/ctfs/write-ups-2017/blob/29056b28ac3afdc026f36f00a597652149ef3225/breakin-ctf-2017/crypto/Can-you-break-the-Feligma!/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `hash_cracking`
**Platform:** Breakin CTF 2017
**Difficulty:** 

## Description

by ironmaniiith The two important hints that were given during the contest were: 1. The key used for encryption may not work during decryption 2. RESET_VAL and STEP need not be changed It was given that the encrypted code obtained after encrypting the secret message with Feligma Encryption algorithm was: )fk~y+ &y{(@ &tqn!- There are some points to note before actually trying to break the Feligma Encryption. These are All the addition, subtraction and multiplication is performed over modulo 41 (TOTAL_CHARS) number space. The transform function used in the encryption ONLY depends on the given number and the index of CONFIG at which it is applied The CONFIG gets updated by value 1 each time th

## Concept

by ironmaniiith The two important hints that were given during the contest were: 1. The key used for encryption may not work during decryption 2. RESET_VAL and STEP need not be changed It was given that the encrypted code obtained after encrypting the secret message with Feligma Encryption algorithm was: )fk~y+ &y{(@ &tqn!- There are some points to note before actually trying to break the Feligma Encryption. These are All the addition, subtraction and multiplication is performed over modulo 41 (TOTAL_CHARS) number space. The transform function used in the encryption ONLY depends on the given number and the index of CONFIG at which it is applied The CONFIG gets updated by value 1 each time th

## Objective

Reproduce the documented solution for Break In 2017 - Can you break the Feligma! and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up
- Write-up (command 2)
- Write-up (command 3)

## Phases

### analysis: Write-up

by ironmaniiith The two important hints that were given during the contest were: 1. The key used for encryption may not work during decryption 2. RESET_VAL and STEP need not be changed It was given that the encrypted code obtained after encrypting the secret message with Feligma Encryption algorithm was: )fk~y+ &y{(@ &tqn!- There are some points to note before actually trying to break the Feligma Encryption. These are All the addition, subtraction and multiplication is performed over modulo 41 (

```javascript
function transform(n, idx) {
    return (n * modExpo(KEY, idx, TOTAL_CHARS)) % TOTAL_CHARS;
}
```

### analysis: Write-up (command 2)

by ironmaniiith The two important hints that were given during the contest were: 1. The key used for encryption may not work during decryption 2. RESET_VAL and STEP need not be changed It was given that the encrypted code obtained after encrypting the secret message with Feligma Encryption algorithm was: )fk~y+ &y{(@ &tqn!- There are some points to note before actually trying to break the Feligma Encryption. These are All the addition, subtraction and multiplication is performed over modulo 41 (

```javascript
function encrypt(n) {
    var aux = forwardPass(n);
    var encrypted_code = backwardPass(aux);
    updateConfig();
    return encrypted_code;
}
```

### analysis: Write-up (command 3)

by ironmaniiith The two important hints that were given during the contest were: 1. The key used for encryption may not work during decryption 2. RESET_VAL and STEP need not be changed It was given that the encrypted code obtained after encrypting the secret message with Feligma Encryption algorithm was: )fk~y+ &y{(@ &tqn!- There are some points to note before actually trying to break the Feligma Encryption. These are All the addition, subtraction and multiplication is performed over modulo 41 (

```javascript
var flip_map = {
    0: 38, 1: 26, 2: 35, 3: 15, 4: 14, 5: 6,
    6: 5, 7: 7, 8: 34, 9: 16, 10: 28,
    11: 19, 12: 17, 13: 22, 14: 4, 15: 3,
    16: 9, 17: 12, 18: 39, 19: 11, 20: 32,
    21: 25, 22: 13, 23: 30, 24: 31, 25: 21,
    26: 1, 27: 37, 28: 10, 29: 33, 30: 23,
    31: 24, 32: 20, 33: 29, 34: 8, 35: 2,
    36: 40, 37: 27, 38: 0, 39: 18, 40: 36
};
```

## Source

- Repository: `ctfs/write-ups-2017`
- Path: `breakin-ctf-2017/crypto/Can-you-break-the-Feligma!/README.md`
- Commit: `29056b28ac3afdc026f36f00a597652149ef3225`
- URL: https://github.com/ctfs/write-ups-2017/blob/29056b28ac3afdc026f36f00a597652149ef3225/breakin-ctf-2017/crypto/Can-you-break-the-Feligma!/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
