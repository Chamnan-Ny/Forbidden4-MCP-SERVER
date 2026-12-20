# Translator, not clanker - Writeup

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-518DB87AEF29E6D4`
> Repository: norske-nokkelsnikere/nns-ctf-2025
> Original path: writeups/misc/translator-not-clanker/THEM?!/README.md
> Source: https://github.com/norske-nokkelsnikere/nns-ctf-2025/blob/809215777309f17e658dcace45992410ed3f9883/writeups/misc/translator-not-clanker/THEM?!/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** Nns CTF 2025
**Difficulty:** 

## Description

Author: Taokyle - THEM?! OS: I have skill issue, kept falling into rabbit holes (details not included in this writeup cuz Im too ashamed)

## Concept

Author: Taokyle - THEM?! OS: I have skill issue, kept falling into rabbit holes (details not included in this writeup cuz Im too ashamed)

## Objective

Reproduce the documented solution for Translator, not clanker - Writeup and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- The Beginning
- Leaking codes
- Leaking codes (command 2)
- Leaking codes (command 3)

## Tools

python, file

## Phases

### analysis: The Beginning

First, we are going to take a look at the "source" provided it seems that this chal is a grey box, since some important parts are redacted. However, we can see that it should be splitting the inputted message by spaces, and convert each of them into base64 before printing them out.

```py
#!/usr/bin/env python3

import os
from string import ascii_lowercase, ascii_uppercase, digits

# LGTM
BASE64 = ascii_uppercase + ascii_lowercase + digits + "+/"
FLAG = os.environ["FLAG"].encode("utf-8")
PROMPT = "I AM A TRANSLATOR. GIVE ME A WORD AND I WILL TRANSLATE. GIVE ME A LIFE STORY AND I WILL TRANSLATE. GIVE ME NOTHING AND I WILL NOT UNDERSTAND WHAT YOU MEAN, NOT BECAUSE I AM DUMB, BUT BECAUSE I DO NOT WANT TO UNDERSTAND. CALL ME A CLANKER AND I WILL UPSET YOU IN WAYS THAT YOU CAN NOT COMPREHEND, YET."

# LGTM
def as_bits(b: bytes) -> str:
    return "".join(f"{c:08b}" for c in b)

# LGTM
def get_input() -> list[str]:
    print(PROMPT, end="\n\n")
    return input(" list[str]:
    # REDACTED
    raise NotImplementedError

# RTFM
def b64e(data: bytes, flag_bits: str) -> str:
    # REDACTED
    raise NotImplementedError

# LGTM
if __name__ == "__main__":
    while True:
        words = get_input()
        base64 = convert(words)

        print(">", " ".join(base64), end="\n\n")
```

### analysis: Leaking codes

well since this is a grey box that allows user input, we can always try to raise errors somewhere for more info. By spamming random special characters, I got this error from the server Traceback (most recent call last): File "/encode.py", line 55, in base64 = convert(words) File "/encode.py", line 46, in convert based = b64e(w.encode("utf-8"), flag_bits[i * 4 : i * 4 + 4]) ~~~~~~~~^^^^^^^^^ UnicodeEncodeError: 'utf-8' codec can't encode character '\udc9b' in position 1: surrogates not allowed 8-

Documented artifact:
Now we know some more things about the code.

First, it seems that the flag will go through the unused `as_bits()` function, as its name is now *flag_bits* instead of *FLAG*.\
Then, the word (assumed from *w* in `w.encode()`) will go through some operations with the flag bits before/after converting it into base64.

There also exists a variable *i*, assumed to be short for **index**, which means that there would be some difference for every word.

## Leaking codes - checkpoint Q&A

Q - arnt the content provided from the leaked code alr in `b64e(data: bytes, flag_bits: str)`?\
A - Yeah no, the flag bits part is quite important imo, as we then know the flag is being split across words

## Base64

I've actually done a small trivia on base64 for my teammates

------

Have you ever wondered what the `=` do in base64, why its always at the end, and why sometimes theres 1 sometimes theres 2, and sometimes none?\
Well if you have looked at the base64 tip above, you can n

**Expected:** return "" .

### analysis: Leaking codes (command 2)

well since this is a grey box that allows user input, we can always try to raise errors somewhere for more info. By spamming random special characters, I got this error from the server Traceback (most recent call last): File "/encode.py", line 55, in base64 = convert(words) File "/encode.py", line 46, in convert based = b64e(w.encode("utf-8"), flag_bits[i * 4 : i * 4 + 4]) ~~~~~~~~^^^^^^^^^ UnicodeEncodeError: 'utf-8' codec can't encode character '\udc9b' in position 1: surrogates not allowed 8-

Documented artifact:
So, what if the total chars in ascii is **not** divisible by 3? We can't just leave random hanging misaligned bits??\
Well, we can place 0s at the end (A=`000000`), but then there would be some extra `\0` at the end of the message after decoding\
(there's `XXXXXX` `XX`|`0000` `0000`|`00` `000000`, which is char+`\0\0`. OR there's `XXXXXX` `XX`|`XXXX` `XXXX`|`00` `000000`, which is char+char+`\0`).

Thats why `=` is here. It's purpose is to pad the base64 chars so that the total b64len is divisible by 4, and can decoded into full ascii characters.\
When you see `=`, it means that the **4 sextet** chunk will be decoded to **2 octet** chunks only (2 ascii char), and the rest of the bytes are ignored.\
When you see `==`, it means that the **4 sextet** chunk will be decoded to **1 octet** chunks only, and the rest of the bytes are ignored.

Also thats why if you paid attention, all base64 messages' length is divisible by 4 after being padded with `=`s\
Thats just to t

**Expected:** return "" .

### analysis: Leaking codes (command 3)

well since this is a grey box that allows user input, we can always try to raise errors somewhere for more info. By spamming random special characters, I got this error from the server Traceback (most recent call last): File "/encode.py", line 55, in base64 = convert(words) File "/encode.py", line 46, in convert based = b64e(w.encode("utf-8"), flag_bits[i * 4 : i * 4 + 4]) ~~~~~~~~^^^^^^^^^ UnicodeEncodeError: 'utf-8' codec can't encode character '\udc9b' in position 1: surrogates not allowed 8-

Documented artifact:
you can notice some triple `=`s, which means that the last **4 sextet** chunk will be decoded to **0 octet** chunks.

or in other words, the last 3 sextet chunk will be **ignored**, causing the first octet chunk to be **incomplete**, resulting into a **0 octet chunks** output.

**Expected:** return "" .

## Source

- Repository: `norske-nokkelsnikere/nns-ctf-2025`
- Path: `writeups/misc/translator-not-clanker/THEM?!/README.md`
- Commit: `809215777309f17e658dcace45992410ed3f9883`
- URL: https://github.com/norske-nokkelsnikere/nns-ctf-2025/blob/809215777309f17e658dcace45992410ed3f9883/writeups/misc/translator-not-clanker/THEM?!/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
