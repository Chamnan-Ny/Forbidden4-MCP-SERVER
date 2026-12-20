# The Great Journey

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-A7EC7D8D649FB2A9`
> Repository: Dvd848/CTFs
> Original path: 2020_Technion/The_Great_Journey.md
> Source: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2020_Technion/The_Great_Journey.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: osint

**Category:** `osint`
**Subcategory:** `username_investigation`
**Platform:** 2020 Technion
**Difficulty:** 

## Description

We need to find somebody, a friend, a wizard (as surprising as it is, his name is not Merlin). The wizard likes the life of solitude. You wouldn't find anything about his great deeds on papers. He likes to do his work in the shadows. This what makes him the best for our work. The last thing we know is that he went out on a journey of photography, never to be heard of again... Times are dire, we need him back ASAP before it will be too late, please find him! We heard that there is one person in Discord that knows where to find him. His name is old man Jankins, he usually resides in his lounge. Make sure to ping him there. https://discord.gg/VsGVvVFBHH If all hope seems lost, try to scout even the social medias. See what you can gather of him. To submit this flag please write the flag as following <REDACTED_FLAG>

## Concept

We need to find somebody, a friend, a wizard (as surprising as it is, his name is not Merlin). The wizard likes the life of solitude. You wouldn't find anything about his great deeds on papers. He likes to do his work in the shadows. This what makes him the best for our work. The last thing we know is that he went out on a journey of photography, never to be heard of again... Times are dire, we need him back ASAP before it will be too late, please find him! We heard that there is one person in Discord that knows where to find him. His name is old man Jankins, he usually resides in his lounge. Make sure to ping him there. https://discord.gg/VsGVvVFBHH If all hope seems lost, try to scout even the social medias. See what you can gather of him. To submit this flag please write the flag as following <REDACTED_FLAG>

## Objective

Reproduce the documented solution for The Great Journey and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Tools

python, file

## Phases

### exploitation: Solution

We start our journey by pinging Old Man Jankins on the Discord server. Seconds later, we get a private DM from him: Wikipedia claims that the answer is "Ego", and we proceed to the next riddle: According to Tolkien Gateway the answer is "Mellon". According to Riddles.com the answer is "A computer keyboard". The numbers (7777 222 666 8 555 2 66 3 7777 66 33 444 4 44 22 666 88 777) are obviously decoded using a Telephone keypad. We can use the following short script to decode the message: Output:

```python
keypad = {
    "2": "abc",
    "3": "def",
    "4": "ghi",
    "5": "jkl",
    "6": "mno",
    "7": "pqrs",
    "8": "tuv",
    "9": "wzyz"
}

input = "7777 222 666 8 555 2 66 3 7777 66 33 444 4 44 22 666 88 777"

for chunk in input.split(" "):
    print(keypad[chunk[0]][len(chunk) - 1], end="")
print("")
```

**Expected:** root@kali:/media/sf_CTFs/technion/The_Great_Journey# python3 keypad.py
<REDACTED_VALUE>
...
root@kali:/media/sf_CTFs/technion/The_Great_Journey# zbarimg qr.png
QR-Code:https://qrgo.page.link/KRHsk
scanned 1 barcode symbols from 1 images in 0.01 seconds

## Source

- Repository: `Dvd848/CTFs`
- Path: `2020_Technion/The_Great_Journey.md`
- Commit: `eaad41f2cb9679fd9be8ce6ab36018ec48008228`
- URL: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2020_Technion/The_Great_Journey.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
