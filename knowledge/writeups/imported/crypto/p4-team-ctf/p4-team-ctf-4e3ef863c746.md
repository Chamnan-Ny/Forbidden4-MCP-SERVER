# Image crackme (re/crypto, 61 solved, 100p)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-BE692EF945736A1E`
> Repository: p4-team/ctf
> Original path: 2018-07-13-meepwn-ctf/re_image/README.md
> Source: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2018-07-13-meepwn-ctf/re_image/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `aes`
**Platform:** 2018 07 13 Meepwn CTF
**Difficulty:** 

## Description

First step was to recover the initial key length: What we do, is simply comparing the part of the file encrypted by first "key expansion", so see if it matches. It should be encrypted using MeePwn flag prefix as key if we got the length correctly. This way we recover the length = 33.

## Concept

First step was to recover the initial key length: What we do, is simply comparing the part of the file encrypted by first "key expansion", so see if it matches. It should be encrypted using MeePwn flag prefix as key if we got the length correctly. This way we recover the length = 33.

## Objective

Reproduce the documented solution for Image crackme (re/crypto, 61 solved, 100p) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Length recovery
- Key recovery

## Tools

python, file

## Phases

### exploitation: Length recovery

First step was to recover the initial key length: What we do, is simply comparing the part of the file encrypted by first "key expansion", so see if it matches. It should be encrypted using MeePwn flag prefix as key if we got the length correctly. This way we recover the length = 33.

```python
with codecs.open("MeePwn.ascii.bak", "r") as flag_file:
    reference_data = flag_file.read()
        
def recover_key_len(reference_data):
    key = "MeePwn"
    while True:
        key += 'A'
        d = popen("image_crackme.exe", 'w')
        d.write(key)
        d.close()
        with codecs.open("MeePwn.ascii", "r") as new_file:
            data = new_file.read()[2 * len(key):2 * len(key) + 6]
            second = reference_data[2 * len(key):2 * len(key) + 6]
            if data == second:
                print(len(key))
                real_len = len(key)
                break
    return key, real_len
```

### exploitation: Key recovery

Now that we know the length, we can proceed to recover the actual flag. We encrypt the reference picture with key consisting of only A but the first character we set to every printable char. Then we check if the characters in the output file, which should have been encrypted using first key character, are correct. If so, we got the right char and we can proceed to set another one. It's important to check not only a single character, but characters from next "key expansions", due to conflicts. An

```python
with codecs.open("MeePwn.ascii.bak", "r") as flag_file:
    reference_data = flag_file.read()

def verify(expansion, data, reference_data, real_len, char_index):
    return data[expansion * real_len:expansion * real_len + char_index + 1] == reference_data[expansion * real_len:expansion * real_len + char_index + 1]

def recover_key(real_len, reference_data):
    key = list("A" * real_len)
    for i in range(real_len):
        for c in string.printable:
            key[i] = c
            d = popen("image_crackme.exe", 'w')
            d.write("".join(key))
            d.close()
            with codecs.open("MeePwn.ascii", "r") as new_file:
                data = new_file.read()
                result = True
                for expansion in range(4):
                    result &= verify(expansion, data, reference_data, real_len, i)
                if result:
                    key[i] = c
                    break
        print("current key = ", "".join(key))
    return "".join(key)
```

**Expected:** output file, which should have been encrypted using first key character, are correct.

## Source

- Repository: `p4-team/ctf`
- Path: `2018-07-13-meepwn-ctf/re_image/README.md`
- Commit: `d7862e2c995fb04599a71f601d3fdababf52934b`
- URL: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2018-07-13-meepwn-ctf/re_image/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
