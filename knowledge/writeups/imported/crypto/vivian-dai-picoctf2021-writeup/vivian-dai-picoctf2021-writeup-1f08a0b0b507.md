# New Caesar

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-75D29A52FE7F3102`
> Repository: vivian-dai/PicoCTF2021-Writeup
> Original path: Cryptography/New Caesar/README.md
> Source: https://github.com/vivian-dai/PicoCTF2021-Writeup/blob/628e5eb69d504234fcb1581cb4c7d3d8c09b4fb8/Cryptography/New%20Caesar/README.md
> License: GPL
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `classical_ciphers`
**Platform:** Unknown
**Difficulty:** 

## Description

We found a brand new type of encryption, can you break the secret code? (Wrap with <REDACTED_FLAG>

## Concept

We found a brand new type of encryption, can you break the secret code? (Wrap with <REDACTED_FLAG>

## Objective

Reproduce the documented solution for New Caesar and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Understanding the Code
- Understanding the Code (command 2)
- Understanding the Code (command 3)
- Solving

## Tools

python

## Phases

### analysis: Understanding the Code

The assert statements show that the key needs to be one character and be a letter between a to p. It is necessary to change the values of flag and key in order to get an output of "mlnklfnknljflfmhjimkmhjhmljhjomhmmjkjpmmjmjkjpjojgjmjpjojojnjojmmkmlmijimhjmmj". Next, I needed to understand what the function b16_encode did as the next line of code was "b16 = b16_encode(flag)" Testing the code "binary = "{0:08b}".format(ord(c))", it outputs the ascii value of c (values in the flag) in binary form.

```python
ALPHABET = string.ascii_lowercase[:16] #a,b,c,d,... p
flag = "redacted"
key = "redacted"
assert all([k in ALPHABET for k in key])
assert len(key) == 1
```

**Expected:** show that the key needs to be one character and be a letter between a to p.

### analysis: Understanding the Code (command 2)

The assert statements show that the key needs to be one character and be a letter between a to p. It is necessary to change the values of flag and key in order to get an output of "mlnklfnknljflfmhjimkmhjhmljhjomhmmjkjpmmjmjkjpjojgjmjpjojojnjojmmkmlmijimhjmmj". Next, I needed to understand what the function b16_encode did as the next line of code was "b16 = b16_encode(flag)" Testing the code "binary = "{0:08b}".format(ord(c))", it outputs the ascii value of c (values in the flag) in binary form.

```python
def b16_encode(plain):
    enc = ""
    for c in plain:
        binary = "{0:08b}".format(ord(c))
        enc += ALPHABET[int(binary[:4], 2)]
        enc += ALPHABET[int(binary[4:], 2)]
    return enc
```

**Expected:** show that the key needs to be one character and be a letter between a to p.

### analysis: Understanding the Code (command 3)

The assert statements show that the key needs to be one character and be a letter between a to p. It is necessary to change the values of flag and key in order to get an output of "mlnklfnknljflfmhjimkmhjhmljhjomhmmjkjpmmjmjkjpjojgjmjpjojojnjojmmkmlmijimhjmmj". Next, I needed to understand what the function b16_encode did as the next line of code was "b16 = b16_encode(flag)" Testing the code "binary = "{0:08b}".format(ord(c))", it outputs the ascii value of c (values in the flag) in binary form.

```python
for i, c in enumerate(b16):
    enc += shift(c, key[i % len(key)])
```

**Expected:** show that the key needs to be one character and be a letter between a to p.

### analysis: Solving

I decided to write code to make the program run in reverse new_caesar_reverse_code I stored the value in the question in the variable enc and as the key could have been any character from a to p, I decided to create a list named b16 so that I can convert the encryption for all possible keys. I first needed to revers the function shift. I looped through each value of enc and converted it for each possible key. We know that the index of i in ALPHABET needs to equal the character we are looking - 9

```python
for i in enc:
    for k in range(len(ALPHABET)):
        index = ALPHABET.index(i)
        if(k <= index):
            b16[k]+=chr(index -k+97)
        else:
            b16[k]+=chr(index +16-k+97)
```

**Expected:** outputs all possible flags given b16: Each value in the flag is equal to the index of b[i] in ALPHABET bitwise shifted 4 bits blus the index of b[i+1] in ALPHABET.

### analysis: Solving (command 2)

I decided to write code to make the program run in reverse new_caesar_reverse_code I stored the value in the question in the variable enc and as the key could have been any character from a to p, I decided to create a list named b16 so that I can convert the encryption for all possible keys. I first needed to revers the function shift. I looped through each value of enc and converted it for each possible key. We know that the index of i in ALPHABET needs to equal the character we are looking - 9

```python
for k in range(len(ALPHABET)):
    flag=""
    b = b16[k]
    for i in range(0, len(b), 2):
        if(b[i+1] in ALPHABET and b[i] in ALPHABET):
            index1 = ALPHABET.index(b[i])
            index2 = ALPHABET.index(b[i+1])
            flag+= chr((index1 <<4) +index2)
    print(flag)
```

**Expected:** outputs all possible flags given b16: Each value in the flag is equal to the index of b[i] in ALPHABET bitwise shifted 4 bits blus the index of b[i+1] in ALPHABET.

## Source

- Repository: `vivian-dai/PicoCTF2021-Writeup`
- Path: `Cryptography/New Caesar/README.md`
- Commit: `628e5eb69d504234fcb1581cb4c7d3d8c09b4fb8`
- URL: https://github.com/vivian-dai/PicoCTF2021-Writeup/blob/628e5eb69d504234fcb1581cb4c7d3d8c09b4fb8/Cryptography/New%20Caesar/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
