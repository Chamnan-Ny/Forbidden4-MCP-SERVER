# Grades

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-20B1AF4F0A5D84FF`
> Repository: xnomas/NetOn-Writeups-2021
> Original path: Grades/README.md
> Source: https://github.com/xnomas/NetOn-Writeups-2021/blob/705698f7cd29dcca0bf8d37e8904754aac31d461/Grades/README.md
> License: GPL
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

The source of the website is fully available, so I downloaded it and here is what it looks like: As promised, the entries are encrypted. We will have to decrypt it somehow, but how?

## Concept

The source of the website is fully available, so I downloaded it and here is what it looks like: As promised, the entries are encrypted. We will have to decrypt it somehow, but how?

## Objective

Reproduce the documented solution for Grades and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Decryption
- Decryption (command 2)

## Phases

### exploitation: Decryption

The encryption function is fully available in the source: The function is available to us in the Dev Tools console! The flag is the first entry of the table, as its the only hardcoded encrypted entry. All the others are computed on load. And here is the proof of concept. NETON{ encrypted with the function is equal to the first 6 letters of ciphertext. Now to just bruteforce the whole flag: var alphabet = "0123456789abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ!_{}"; var ciphertext = "nUK<

```js
function encrypt(_0x40a681) {
    var _0x16b830 = 0x20, _0x561689 = 0x5e, _0x3db275 = 0x0, _0x38a41d = '';
    for (var _0x278871 = 0x0; _0x278871 < _0x40a681['length']; _0x278871++) {
        _0x38a41d = _0x38a41d + String['fromCharCode']((_0x40a681['charCodeAt'](_0x278871) + _0x3db275) % _0x561689 + _0x16b830), _0x3db275 = _0x3db275 + _0x40a681['charCodeAt'](_0x278871);
    }
    return _0x38a41d;
}
```

### exploitation: Decryption (command 2)

The encryption function is fully available in the source: The function is available to us in the Dev Tools console! The flag is the first entry of the table, as its the only hardcoded encrypted entry. All the others are computed on load. And here is the proof of concept. NETON{ encrypted with the function is equal to the first 6 letters of ciphertext. Now to just bruteforce the whole flag: var alphabet = "0123456789abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ!_{}"; var ciphertext = "nUK<

Documented artifact:
FLAG: <REDACTED_FLAG>

## Source

- Repository: `xnomas/NetOn-Writeups-2021`
- Path: `Grades/README.md`
- Commit: `705698f7cd29dcca0bf8d37e8904754aac31d461`
- URL: https://github.com/xnomas/NetOn-Writeups-2021/blob/705698f7cd29dcca0bf8d37e8904754aac31d461/Grades/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
