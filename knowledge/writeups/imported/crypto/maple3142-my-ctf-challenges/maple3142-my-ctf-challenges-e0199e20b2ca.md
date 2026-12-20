# pekobot

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-EC74B43815E62EDF`
> Repository: maple3142/My-CTF-Challenges
> Original path: AIS3 Pre-exam 2022/pekobot/README.md
> Source: https://github.com/maple3142/My-CTF-Challenges/blob/7b3e786a2c20812f4da23536c7817bdfe8113dd6/AIS3%20Pre-exam%202022/pekobot/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `xor`
**Platform:** AIS 3 Pre Exam 2022
**Difficulty:** 

## Description

こんぺこ！I am a bot imitating Pekora. You can talk with me through Elliptic-curve Diffie–Hellman protocol! https://www.youtube.com/watch?v=HP3Xu3QO-f4

## Concept

こんぺこ！I am a bot imitating Pekora. You can talk with me through Elliptic-curve Diffie–Hellman protocol! https://www.youtube.com/watch?v=HP3Xu3QO-f4

## Objective

Reproduce the documented solution for pekobot and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Tools

python, sage

## Phases

### exploitation: Solution

解題關鍵在於 elliptic_curve.py 中的 Point.init: 可以發現它並沒有檢查 $(x,y)$ 是否為 curve 的一點，所以這就能透過 Invalid Curve Attack 去做攻擊。

```python
class Point:
    def __init__(self, curve, x, y):
        if curve == None:
            self.curve = self.x = self.y = None
            return
        self.curve = curve
        self.x = x % curve.p
        self.y = y % curve.p
```

## Source

- Repository: `maple3142/My-CTF-Challenges`
- Path: `AIS3 Pre-exam 2022/pekobot/README.md`
- Commit: `7b3e786a2c20812f4da23536c7817bdfe8113dd6`
- URL: https://github.com/maple3142/My-CTF-Challenges/blob/7b3e786a2c20812f4da23536c7817bdfe8113dd6/AIS3%20Pre-exam%202022/pekobot/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
