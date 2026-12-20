---
id: challenge-crypto1c-169011
name: crypto1c
description: Original String (cut for comfort): This one definetly took the longest of the crypto1 series, and I needed lots of help with it, but I did manage to get it eventually, the hint was pretty unhelpful, so I went on my own and tried all I could think of, my first attempt was base7 encoding, but it failed, after that I remembered the hint given in the challenge description, it was For crypto1c, start with "0" not "1". , rereading that helped me realize, it had to be Binary, so I thought of as many ways to get binary from this string. After doing everything that is shown above, I asked around, I end
category: crypto
triggers: [crypto1c, general, cct 2019]
tools: [pycryptodome]
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: jesusgavancho-writeups-9a3b6fc9eca3
source_type: challenge
version: 1.0.0
level: technique
depends_on: [crypto-category-overview]
references: [skill:crypto-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# crypto1c

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-writeups-9a3b6fc9eca3.json` (`TECH-A4E5742407D4FB67`)
**Source validation:** `imported`

## When to use

- crypto1c
- general
- Cct 2019

## Steps

### 1. Solution

Original String (cut for comfort): This one definetly took the longest of the crypto1 series, and I needed lots of help with it, but I did manage to get it eventually, the hint was pretty unhelpful, so I went on my own and tried all I could think of, my first attempt was base7 encoding, but it failed, after that I remembered the hint given in the challenge description, it was For crypto1c, start with "0" not "1". , rereading that helped me realize, it had to be Binary, so I thought of as many wa

```bash
from Crypto.Util.number import long_to_bytes

enc = "(HUGE DAMN NUMBER)"
result = ""
```

**Expected:** 1112211214131111212313122221112162121112411221322111216211211311416311321142112113222162222241132131133161122112141311112123131222211121632212141212331222211.... ... Last one of the basic batch. But is it compression, encoding, or encryption?

### 2. Solution (command 2)

Original String (cut for comfort): This one definetly took the longest of the crypto1 series, and I needed lots of help with it, but I did manage to get it eventually, the hint was pretty unhelpful, so I went on my own and tried all I could think of, my first attempt was base7 encoding, but it failed, after that I remembered the hint given in the challenge description, it was For crypto1c, start with "0" not "1". , rereading that helped me realize, it had to be Binary, so I thought of as many wa Documented artifact: for i in range(len(enc)): # Looping through the big number, this is the reason I made it a # string, since it's easier to iterate over it this way. binary = '0' if i % 2 == 0 else '1' # Now the cool stuff starts! here I used a one liner to check # if the i (the index) is odd or even, this determines if our # binary number will be a 1 or a 0. result+=binary*int(enc[i]) # Now for the end, we append the binary number # to the string n times (n being our number)

**Expected:** 1112211214131111212313122221112162121112411221322111216211211311416311321142112113222162222241132131133161122112141311112123131222211121632212141212331222211.... ... Last one of the basic batch. But is it compression, encoding, or encryption?

### 3. Solution (command 3)

Original String (cut for comfort): This one definetly took the longest of the crypto1 series, and I needed lots of help with it, but I did manage to get it eventually, the hint was pretty unhelpful, so I went on my own and tried all I could think of, my first attempt was base7 encoding, but it failed, after that I remembered the hint given in the challenge description, it was For crypto1c, start with "0" not "1". , rereading that helped me realize, it had to be Binary, so I thought of as many wa Documented artifact: flag = long_to_bytes(int(result, 2)).decode("ASCII") print(flag)

**Expected:** 1112211214131111212313122221112162121112411221322111216211211311416311321142112113222162222241132131133161122112141311112123131222211121632212141212331222211.... ... Last one of the basic batch. But is it compression, encoding, or encryption?

## Placeholders to review

`HUGE`, `DAMN`, `NUMBER`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
