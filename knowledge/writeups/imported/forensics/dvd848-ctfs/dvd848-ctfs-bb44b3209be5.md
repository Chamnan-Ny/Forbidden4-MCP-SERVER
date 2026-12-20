# DialUp

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-A45E2EEE4D1FF5D5`
> Repository: Dvd848/CTFs
> Original path: 2024_GoogleCTF_BQ/DialUp.md
> Source: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2024_GoogleCTF_BQ/DialUp.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** 2024 GoogleCTF BQ
**Difficulty:** 

## Description

It's a familiar sound to anyone who's ever dialed a phone. What's this caller trying to say? A *.wav file, dtmf_challenge.wav, was attached.

## Concept

It's a familiar sound to anyone who's ever dialed a phone. What's this caller trying to say? A *.wav file, dtmf_challenge.wav, was attached.

## Objective

Reproduce the documented solution for DialUp and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution
- Solution (command 2)

## Tools

python, file, pycryptodome

## Phases

### exploitation: Solution

The WAV file contains DTMF tones, as the name suggests. Using a tool such as this one, we can decode the content: Let's view that as ASCII:

Documented artifact:
0001s 111..000..222..777..444..
0002s 000..444..555..333..666..
0003s 888..777..111..444..222..
0004s 888..555..222..333..111..
0005s 777..888..666..444..000..
0006s 999..888..777..888..444..
0007s 222..999..999..666..222..
0008s 666..111..888..333..222..
0009s 999..777..444..666..444..
0010s 111..000..000..222..222..
0011s 111..

Decoded: 102740453687142852317864098784299626183297464100221

### exploitation: Solution (command 2)

The WAV file contains DTMF tones, as the name suggests. Using a tool such as this one, we can decode the content: Let's view that as ASCII:

```python
>>> from Crypto.Util.number import long_to_bytes
>>> long_to_bytes(102740453687142852317864098784299626183297464100221)
b'<REDACTED_FLAG>'
```

## Source

- Repository: `Dvd848/CTFs`
- Path: `2024_GoogleCTF_BQ/DialUp.md`
- Commit: `eaad41f2cb9679fd9be8ce6ab36018ec48008228`
- URL: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2024_GoogleCTF_BQ/DialUp.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
