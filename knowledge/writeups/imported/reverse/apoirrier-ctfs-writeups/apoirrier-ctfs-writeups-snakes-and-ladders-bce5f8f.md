# Snakes and Ladders

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-6EA66ABC681C4DC5`
> Repository: apoirrier/CTFs-writeups
> Original path: AwesomeCTF2020/Reversing/Snakes.md
> Source: https://github.com/apoirrier/CTFs-writeups/blob/ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc/AwesomeCTF2020/Reversing/Snakes.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** AwesomeCTF 2020
**Difficulty:** 

## Description

This is a reversing challenge, where we get the encryption of a flag and the program to encrypt data. The objective is to write the decryption function.

## Concept

Reproduce the documented solution for Snakes and Ladders and recover the flag.

## Objective

Reproduce the documented solution for Snakes and Ladders and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 0/2 snippets parsed; none executed.

## Indicators

- Solution
- Solution (command 2)

## Tools

python, file

## Phases

### exploitation: Solution

Let's analyse the encryption function. The ciphertext is composed of two parts: endtext and hex_xored. hex_xored is the hex encoded string of aaaaaaaaaaaaaaa xor randtext, with randtext being all odd characters of the input buffer. endtext is created using the for loop. some_text is initialised with all even characters of the input buffer, then each character in some_text corresponds to one character of endtext. If the character is a lowercase letter, then 14 is added to it, and if if goes beyon

```python
def encrypt(a):
    some_text = a[::2]

    randnum = 14
    text_length = len(some_text)
    endtext = ""
    for i in range(1, text_length + 1):
      weirdtext = some_text[i - 1]
      if weirdtext >= "a" and weirdtext  "z":
              weirdtext = chr(ord(weirdtext) - 26)
      endtext += weirdtext
    randtext = a[1::2]

    xored = xor("aaaaaaaaaaaaaaa", randtext)
    hex_xored = xored.encode("utf-8").hex()
    return endtext + hex_xored
```

### exploitation: Solution (command 2)

Let's analyse the encryption function. The ciphertext is composed of two parts: endtext and hex_xored. hex_xored is the hex encoded string of aaaaaaaaaaaaaaa xor randtext, with randtext being all odd characters of the input buffer. endtext is created using the for loop. some_text is initialised with all even characters of the input buffer, then each character in some_text corresponds to one character of endtext. If the character is a lowercase letter, then 14 is added to it, and if if goes beyon

```python
def decrypt(msg):
    end_text = msg[:len(msg)//3]
    hex_xored = msg[len(msg)//3+1:]
    
    xored = bytes.fromhex("0" + hex_xored).decode()
    randtext = xor("aaaaaaaaaaaaaaa", xored)

    some_text = ""
    for c in end_text:
        if c  'z':
            some_text += c
        else:
            c2 = ord(c) - 14
            if c2 < ord('a'):
                c2 += 26
            some_text += chr(c2)

    for c1,c2 in zip(some_text, randtext):
        print(c1, end="")
        print(c2, end="")
```

## Source

- Repository: `apoirrier/CTFs-writeups`
- Path: `AwesomeCTF2020/Reversing/Snakes.md`
- Commit: `ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc`
- URL: https://github.com/apoirrier/CTFs-writeups/blob/ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc/AwesomeCTF2020/Reversing/Snakes.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
