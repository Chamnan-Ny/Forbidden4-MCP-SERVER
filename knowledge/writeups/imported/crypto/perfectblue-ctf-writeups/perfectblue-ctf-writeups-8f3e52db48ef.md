# RE02

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-DBA9736C654226DF`
> Repository: perfectblue/ctf-writeups
> Original path: 2020/whitehat-grandprix-2020/re02/readme.md
> Source: https://github.com/perfectblue/ctf-writeups/blob/db9b964bf35c210567ea508383e91a9c423adaee/2020/whitehat-grandprix-2020/re02/readme.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `aes`
**Platform:** 2020
**Difficulty:** 

## Description

This challenge, I say was a pretty guessy one. I'd say, definitely not what you would want to be going for when writing an RE challenge. Probably a good RE challenge should give pretty much everything the solver needs to get the flag. (For example, the binary could give some reversible progression of steps that somehow derives some user input to make the actual flag). So I started out doing the basic rev (there wasn't much to reverse), but my teammates did some of the guessing parts.

## Concept

This challenge, I say was a pretty guessy one. I'd say, definitely not what you would want to be going for when writing an RE challenge. Probably a good RE challenge should give pretty much everything the solver needs to get the flag. (For example, the binary could give some reversible progression of steps that somehow derives some user input to make the actual flag). So I started out doing the basic rev (there wasn't much to reverse), but my teammates did some of the guessing parts.

## Objective

Reproduce the documented solution for RE02 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Reversing work
- Guess G0d
- Guess G0d (command 2)

## Tools

python, strace, pycryptodome

## Phases

### analysis: Reversing work

When extracting the binary, we find that it is packed by UPX, simply run: We find locate the main function (the address pointed in RDI in the _start function) and start doing RE'ing (see the [linux_chall.c][1]) for the clean version of the code. The program starts with checking if there's a debugger/strace running. This then sets a variable, (which should be 0xe27fdee2 if no debugger is present). Then it provides some message asking us to guess the key and a hexdump DF6C24C58419A0A15127F614BCE0C

```bash
upx -d linux_chall
```

### analysis: Guess G0d

There shouldn't ever be a case where you need to guess something. One of my teammates decided to relook at this, and find that this hexdump provided earlier is actually a AES encrypted message!!! :( This gives us a properly decoded message (properly padded and all) of ccbf9759. This took us probably hours to figure out. Now we have e27fdee2ccbf9759ee5ff721e3595e9e. The next guess component was trying to incorporate some base64url thing into this :( Again this took us hours to figure out At the v

```python
from Crypto.Cipher import AES
key = "00000000e27fdee2"
ct = "DF6C24C58419A0A15127F614BCE0CA05".decode("hex")
cipher = AES.new(key, AES.MODE_ECB)
res = cipher.decrypt(ct)
print res
```

**Expected:** gives us a properly decoded message (properly padded and all) of ccbf9759.

### analysis: Guess G0d (command 2)

There shouldn't ever be a case where you need to guess something. One of my teammates decided to relook at this, and find that this hexdump provided earlier is actually a AES encrypted message!!! :( This gives us a properly decoded message (properly padded and all) of ccbf9759. This took us probably hours to figure out. Now we have e27fdee2ccbf9759ee5ff721e3595e9e. The next guess component was trying to incorporate some base64url thing into this :( Again this took us hours to figure out At the v

```bash
echo e27fdee2ccbf9759ee5ff721e3595e9e | xxd -r -p | base64 | tr '/' '_'
```

**Expected:** gives us a properly decoded message (properly padded and all) of ccbf9759.

## Source

- Repository: `perfectblue/ctf-writeups`
- Path: `2020/whitehat-grandprix-2020/re02/readme.md`
- Commit: `db9b964bf35c210567ea508383e91a9c423adaee`
- URL: https://github.com/perfectblue/ctf-writeups/blob/db9b964bf35c210567ea508383e91a9c423adaee/2020/whitehat-grandprix-2020/re02/readme.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
