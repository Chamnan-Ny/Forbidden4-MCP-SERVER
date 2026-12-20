# college-rowing-team

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-8EB3578EF2ED40C7`
> Repository: Dvd848/CTFs
> Original path: 2021_picoCTF_redpwn/college-rowing-team.md
> Source: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2021_picoCTF_redpwn/college-rowing-team.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `rsa`
**Platform:** picoCTF
**Difficulty:** 

## Description

I just joined my college's rowing team! To make a good first impression, I started sending my teammates positive automated messages every day. I even send them flags from time to time! Two files were attached:

## Concept

I just joined my college's rowing team! To make a good first impression, I started sending my teammates positive automated messages every day. I even send them flags from time to time! Two files were attached:

## Objective

Reproduce the documented solution for college-rowing-team and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Tools

python, pycryptodome

## Phases

### exploitation: Solution

We can see that together with the flag, we have three more plaintext messages that are encrypted: We get all the encryption results but we don't know which ciphertext corresponds to which plaintext. The challenge name hints towards using the Chinese remainder theorem. The simplest way to automatically solve this challenge is to use RsaCtfTool on the ciphertexts until it decrypts the flag:

```python
b'I just cannot wait for rowing practice today!',
    b'I hope we win that big rowing match next week!',
    b'Rowing is such a fun sport!'
```

**Expected:** ┌──(user@kali)-[/media/sf_CTFs/pico/college-rowing-team]
└─$ ~/utils/crypto/RsaCtfTool/RsaCtfTool.py -n 19928073532667002674271126242460424264678302463110874370548818138542019092428748404842979311103440183470341730391245820461360581989271804887458051852613435204857098017249255006951581790650329570721461311276897625064269097611296994752278236116594018565111511706468113995740555227723579333780825133947488456834006391113674719045468317242000478209048237262125983164844808938206933531765230386987211125968246026721916610034981306385276396371953013685639581894384852327010462345466019070637326891690322855254242653309376909918630162231006323084408189767751387637751885504520154800908122596020421247199812233589471220112129 -e 3 --uncipher 8689389100672499528385481301439087717273516386903616949656546173774192682927325242648413890550071227956688157826282369662041586491659065155771103598281069022737778452546626577692262525413589696647290577661372237087110764081914059162704059240286750444933936355910

## Source

- Repository: `Dvd848/CTFs`
- Path: `2021_picoCTF_redpwn/college-rowing-team.md`
- Commit: `eaad41f2cb9679fd9be8ce6ab36018ec48008228`
- URL: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2021_picoCTF_redpwn/college-rowing-team.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
