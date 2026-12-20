# 1943

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-FCA9F9F07E0E6186`
> Repository: Dvd848/CTFs
> Original path: 2023_GoogleCTF_BQ/1943.md
> Source: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2023_GoogleCTF_BQ/1943.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** 2023 GoogleCTF BQ
**Difficulty:** 

## Description

The Venona Project was a joint American-British counterintelligence program, with the goal of decrypting Soviet intelligence communications. While the program was initiated during World War II, when the Soviet Union was an ally of the US, it continued into the early Cold War. The Soviet intelligence agencies used a variety of encryption methods to protect their communications, but the Venona cryptanalysts were able to break many of these codes through a combination of skill, perseverance, and luck. One of the most important breakthroughs came in 1946, when the Venona team discovered that the Soviets were reusing one-time pads, which are theoretically unbreakable if used correctly. However, t

## Concept

The Venona Project was a joint American-British counterintelligence program, with the goal of decrypting Soviet intelligence communications. While the program was initiated during World War II, when the Soviet Union was an ally of the US, it continued into the early Cold War. The Soviet intelligence agencies used a variety of encryption methods to protect their communications, but the Venona cryptanalysts were able to break many of these codes through a combination of skill, perseverance, and luck. One of the most important breakthroughs came in 1946, when the Venona team discovered that the Soviets were reusing one-time pads, which are theoretically unbreakable if used correctly. However, t

## Objective

Reproduce the documented solution for 1943 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Challenge 0
- Challenge 0 (command 2)
- Challenge 0 (command 3)
- Challenge 1

## Tools

socat, python, pwntools, file, dcode

## Phases

### analysis: Challenge 0

We captured enemy spy and intercepted a message. According to our cryptanalysts, it's encrypted with an unbreakable cipher. Fortunately, the spy lacks key management skills and carried this key: "VGhlIFZlbm9uYSBwcm9qZWN0IHdhcyBhIFVuaXRlZCBTdGF0ZXMgY291bnRlcmludGVsbGlnZW5jZSBwcm9ncmFtIGluaXRpYXRlZCBkdXJpbmcgV29ybGQgV2FyIElJLg==". We sent you a copy of the message. Decrypt it. Your password is "Sidney". Remember, connect to your terminal with the command: "socat file:tty,rawer tcp:otp0.2023-bq.ctf

```bash
┌──(user@kali)-[/media/sf_CTFs/google/1943/0]
└─$ echo VGhlIFZlbm9uYSBwcm9qZWN0IHdhcyBhIFVuaXRlZCBTdGF0ZXMgY291bnRlcmludGVsbGlnZW5jZSBwcm9ncmFtIGluaXRpYXRlZCBkdXJpbmcgV29ybGQgV2FyIElJLg== | base64 -d
The Venona project was a United States counterintelligence program initiated during World War II.
```

### analysis: Challenge 0 (command 2)

We captured enemy spy and intercepted a message. According to our cryptanalysts, it's encrypted with an unbreakable cipher. Fortunately, the spy lacks key management skills and carried this key: "VGhlIFZlbm9uYSBwcm9qZWN0IHdhcyBhIFVuaXRlZCBTdGF0ZXMgY291bnRlcmludGVsbGlnZW5jZSBwcm9ncmFtIGluaXRpYXRlZCBkdXJpbmcgV29ybGQgV2FyIElJLg==". We sent you a copy of the message. Decrypt it. Your password is "Sidney". Remember, connect to your terminal with the command: "socat file:tty,rawer tcp:otp0.2023-bq.ctf

Documented artifact:
╔══════════════╗ ╔═══════════════════════════════════════════════════════════╗
                  ║                                                           ║
   Spy : Sidney   ║                                                           ║
                  ║                                                           ║
 ╚══════════════╝ ║      Hello! Use up/down arrows to navigate. Press         ║
 ╔══════════════╗ ║      ENTER to enter menus, decrypt messages, and          ║
   .:: Inbox ::.  ║      submit keys. Use ESC to quit.                        ║
                  ║                                                           ║
   -> Welcome     ║                                                           ║
      Fire        ║                                                           ║
      Important   ║                                                           ║
      Spam        ║                                                           ║
      Emergency

### analysis: Challenge 0 (command 3)

We captured enemy spy and intercepted a message. According to our cryptanalysts, it's encrypted with an unbreakable cipher. Fortunately, the spy lacks key management skills and carried this key: "VGhlIFZlbm9uYSBwcm9qZWN0IHdhcyBhIFVuaXRlZCBTdGF0ZXMgY291bnRlcmludGVsbGlnZW5jZSBwcm9ncmFtIGluaXRpYXRlZCBkdXJpbmcgV29ybGQgV2FyIElJLg==". We sent you a copy of the message. Decrypt it. Your password is "Sidney". Remember, connect to your terminal with the command: "socat file:tty,rawer tcp:otp0.2023-bq.ctf

Documented artifact:
╔══════════════╗ ╔═══════════════════════════════════════════════════════════╗
                  ║                                                           ║
   Spy : Sidney   ║                                                           ║
                  ║                                                           ║
 ╚══════════════╝ ║      Sidney's here. Get ready to capture the              ║
 ╔══════════════╗ ║      <REDACTED_FLAG>                                    ║
   .:: Inbox ::.  ║                                                           ║
                  ║                                                           ║
      Welcome     ║                                                           ║
      Fire        ║                                                           ║
      Important   ║                                                           ║
   -> Spam        ║                                                           ║
      Emergency   ║

### analysis: Challenge 1

Phew, that was close... but you decrypted that one and escaped the ambush in time! Sidney Rilley, you've done it again. They almost got lucky this one time. The enemy continues to use unbreakable encryption. Hopefully, they made at least one mistake and you'll be able to find and exploit it. If they keep reusing the cipher, just like they repeatedly use your name, maybe we can eventually find a way to defeat it. Login to your terminal (your password is 'Sidney'). Maybe you can decrypt at least o

Documented artifact:
╔══════════════╗ ╔═══════════════════════════════════════════════════════════╗
                  ║                                                           ║
   Spy : Sidney   ║                                                           ║
                  ║      bWqznPKmVMkt0Obu8bAINKvcBYpurA2yC0NKkUTXWw24Y        ║
 ╚══════════════╝ ║      8AtW9eK9+zipS2Cs6qBHDF7Jpn4z2jm2iT/RWXw6QbQgN        ║
 ╔══════════════╗ ║      b2Ty64i5IuVZxpHsZ6GGr860eM7g==                       ║
   .:: Inbox ::.  ║                                                           ║
                  ║      dmrn1eTjXYw8y+bIx4V4buP0UcJ8qhG+X3hGnFiSTFiJZ        ║
      Welcome     ║      skgTI7Tssv9uDeE/b+QGjVsZdX63X28k0rfanPYvBrFja        ║
      Fire        ║      L2UWucmIMLX+lyEtZtHGD26EmF9g==                       ║
      Important   ║                                                           ║
      Spam        ║      amqiy6HpTN5ox6/fypQqaavmRIRq+0jGF05W2FWWW1+vL        ║
      Emergency

**Expected:** ┌──(user@kali)-[/media/sf_CTFs/google/1943/1]
└─$ python3 solve.py
[*] XORing 0 and 1
[*] Found readable string at offset 4: b'{0e1x6tO[PP*)L'
[*] Found readable string at offset 9: b'vuJB\\].!E1hbgx'
[*] Found readable string at offset 16: b'%]8<{+he9^,}}!'
[*] Found readable string at offset 17: b'E!$fo1x=Vi-l$s'
[*] Found readable string at offset 18: b'9=~ru! Rah<5v1'
[*] Found readable string at offset 19: b'%gjheyOe`yeg4U'
[*] Found readable string at offset 21: b'ki` R!yu(ruAdm'
[*] Found readable string at offset 23: b'a!Wxd11~8T%yls'
[*] Found readable string at offset 24: b'9N`yuhc<\\`)}v='
[*] Found readable string at offset 25: b'Vyah,:!Xhl-g8='
[*] Found readable string at offset 26: b'axp1~xEldh7)8!'
[*] Found readable string at offset 28: b'q0{!X(}dz<<REDACTED_FLAG>d:-0(B?m{b'
[*] Found readable string at offset 32: b'\\pey~t-,Jz=jg*'
[*] Found readable string at offset 33: b'h
...
[*] XORing 0 and 1
[*] Found readable string at offset 53: b'ogy. <REDACTED_FLAG>'
[*] XORing 0 and 2
[*] Found readable string at offset 51: b'ology. <REDACTED_FLAG>'
[*] Found readable string at offset 62: b

### analysis: Challenge 1 (command 2)

Phew, that was close... but you decrypted that one and escaped the ambush in time! Sidney Rilley, you've done it again. They almost got lucky this one time. The enemy continues to use unbreakable encryption. Hopefully, they made at least one mistake and you'll be able to find and exploit it. If they keep reusing the cipher, just like they repeatedly use your name, maybe we can eventually find a way to defeat it. Login to your terminal (your password is 'Sidney'). Maybe you can decrypt at least o

```python
from pwn import *

import string
import base64
import itertools

ciphers = [
    "bWqznPKmVMkt0Obu8bAINKvcBYpurA2yC0NKkUTXWw24Y8AtW9eK9+zipS2Cs6qBHDF7Jpn4z2jm2iT/RWXw6QbQgNb2Ty64i5IuVZxpHsZ6GGr860eM7g==",
    "dmrn1eTjXYw8y+bIx4V4buP0UcJ8qhG+X3hGnFiSTFiJZskgTI7Tssv9uDeE/b+QGjVsZdX63X28k0rfanPYvBrFjaL2UWucmIMLX+lyEtZtHGD26EmF9g==",
    "amqiy6HpTN5ox6/fypQqaavmRIRq+0jGF05W2FWWW1+vL84iRoDd5uXzvmOG9v6RDDw1JID73Hjljg7GZj7N/Q6KycvxAjuJmJ8TRbxrHcYzWVL07UWM6g==",
    "A7K+WILzJAdYo41+QSfb/Ud6MvX+cIopvwYoAcP5V3Y+6g2vYtZdzlulJPc1jvu1uDIgz1hjbLxAz6ya6zzIR7zc8Q9xeqJid/8KOg7HPhD/QI7Ohyj4Sg=="
]

crib = b"multi-time pad"

for i, j in itertools.combinations(range(len(ciphers)), 2):
    log.info(f"XORing {i} and {j}")
    xored = xor(base64.b64decode(ciphers[i]), base64.b64decode(ciphers[j]))
    for offset in range(len(xored) - len(crib) + 1):
        output = xor(xored[offset:offset+len(crib)], crib)
        if all(chr(c) in string.printable for c in output):
            log.info(f"Found readable string at offset {offset}: {output}")
```

**Expected:** ┌──(user@kali)-[/media/sf_CTFs/google/1943/1]
└─$ python3 solve.py
[*] XORing 0 and 1
[*] Found readable string at offset 4: b'{0e1x6tO[PP*)L'
[*] Found readable string at offset 9: b'vuJB\\].!E1hbgx'
[*] Found readable string at offset 16: b'%]8<{+he9^,}}!'
[*] Found readable string at offset 17: b'E!$fo1x=Vi-l$s'
[*] Found readable string at offset 18: b'9=~ru! Rah<5v1'
[*] Found readable string at offset 19: b'%gjheyOe`yeg4U'
[*] Found readable string at offset 21: b'ki` R!yu(ruAdm'
[*] Found readable string at offset 23: b'a!Wxd11~8T%yls'
[*] Found readable string at offset 24: b'9N`yuhc<\\`)}v='
[*] Found readable string at offset 25: b'Vyah,:!Xhl-g8='
[*] Found readable string at offset 26: b'axp1~xEldh7)8!'
[*] Found readable string at offset 28: b'q0{!X(}dz<<REDACTED_FLAG>d:-0(B?m{b'
[*] Found readable string at offset 32: b'\\pey~t-,Jz=jg*'
[*] Found readable string at offset 33: b'h
...
[*] XORing 0 and 1
[*] Found readable string at offset 53: b'ogy. <REDACTED_FLAG>'
[*] XORing 0 and 2
[*] Found readable string at offset 51: b'ology. <REDACTED_FLAG>'
[*] Found readable string at offset 62: b

### analysis: Challenge 1 (command 3)

Phew, that was close... but you decrypted that one and escaped the ambush in time! Sidney Rilley, you've done it again. They almost got lucky this one time. The enemy continues to use unbreakable encryption. Hopefully, they made at least one mistake and you'll be able to find and exploit it. If they keep reusing the cipher, just like they repeatedly use your name, maybe we can eventually find a way to defeat it. Login to your terminal (your password is 'Sidney'). Maybe you can decrypt at least o

Documented artifact:
┌ Decryptions ────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────┐
│  1   ___________________________________________________ology. <REDACTED_FLAG>
│  2   ___________________________________________________, multi-time pad_____________________                                                                                   │
│  3   ___________________________________________________multi-time pad. _____________________                                                                                   │
│                                                                                                                                                                                 │
└────────────────────────────────────────────────────────────────────────────

**Expected:** ┌──(user@kali)-[/media/sf_CTFs/google/1943/1]
└─$ python3 solve.py
[*] XORing 0 and 1
[*] Found readable string at offset 4: b'{0e1x6tO[PP*)L'
[*] Found readable string at offset 9: b'vuJB\\].!E1hbgx'
[*] Found readable string at offset 16: b'%]8<{+he9^,}}!'
[*] Found readable string at offset 17: b'E!$fo1x=Vi-l$s'
[*] Found readable string at offset 18: b'9=~ru! Rah<5v1'
[*] Found readable string at offset 19: b'%gjheyOe`yeg4U'
[*] Found readable string at offset 21: b'ki` R!yu(ruAdm'
[*] Found readable string at offset 23: b'a!Wxd11~8T%yls'
[*] Found readable string at offset 24: b'9N`yuhc<\\`)}v='
[*] Found readable string at offset 25: b'Vyah,:!Xhl-g8='
[*] Found readable string at offset 26: b'axp1~xEldh7)8!'
[*] Found readable string at offset 28: b'q0{!X(}dz<<REDACTED_FLAG>d:-0(B?m{b'
[*] Found readable string at offset 32: b'\\pey~t-,Jz=jg*'
[*] Found readable string at offset 33: b'h
...
[*] XORing 0 and 1
[*] Found readable string at offset 53: b'ogy. <REDACTED_FLAG>'
[*] XORing 0 and 2
[*] Found readable string at offset 51: b'ology. <REDACTED_FLAG>'
[*] Found readable string at offset 62: b

### analysis: Challenge 2

Consider us impressed, Sidney! We caught the spy leaking our weapons technology thanks to your outstanding crypto skills. You deserve a promotion, sir! But first things first: we intercepted a message that's short. Key information hides in there. Can you decrypt it? Connect to your terminal with the command: "socat file:tty,rawer tcp:otp2.2023-bq.ctfcompetition.com:1337". Your password is "Sidney". The enemy hasn't given up on the unbreakable encryption scheme just yet. HINT: A short key repeats

Documented artifact:
╔══════════════╗ ╔═══════════════════════════════════════════════════════════╗
                  ║                                                           ║
   Spy : Sidney   ║     Hello Sidney,                                         ║
                  ║                                                           ║
 ╚══════════════╝ ║     Could you decrypt the intercepted message?            ║
 ╔══════════════╗ ║                                                           ║
   .:: Inbox ::.  ║     Don't forget to recover the key!                      ║
                  ║                                                           ║
      Welcome     ║     CzE/WxwcDwc/EBRRYz0yXD5JPgw5FlddFzwjWyEIGgw4E         ║
      Fire        ║     VkKJjU2FCNJGgw4EQpdNDEoD20eCwUnRRgTJ3QxHmobC0         ║
      Important   ║     ksChATJHQyFG0aGhsiDhxdMDspFWNJIgw/QgpdLjEjD20         ║
      Spam        ║     IGkk/DRxdDDUtWx8ACg4uRQkRIjoyWyIHTiQqFxoVY2Vy         ║
      Emergency

**Expected:** Hey Quantum, it's Pers. The latest weapon tests went well and we're going to strike soon. Let's meet at the Oak Ridge plant on March 14. Make sure no-one follows you. Especially, Sidney. Leaks could be devastating so make sure to delete this message as soon as possible.

## Source

- Repository: `Dvd848/CTFs`
- Path: `2023_GoogleCTF_BQ/1943.md`
- Commit: `eaad41f2cb9679fd9be8ce6ab36018ec48008228`
- URL: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2023_GoogleCTF_BQ/1943.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
