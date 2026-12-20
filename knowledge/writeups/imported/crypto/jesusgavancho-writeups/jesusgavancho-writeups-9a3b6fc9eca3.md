# crypto1c

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-A4E5742407D4FB67`
> Repository: jesusgavancho/writeups
> Original path: cct2019/crypto1/crypto1c/README.md
> Source: https://github.com/jesusgavancho/writeups/blob/fe9a270b46baf7ba2b5065c8942a5ab1c2997a7c/cct2019/crypto1/crypto1c/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** Cct 2019
**Difficulty:** 

## Description

Original String (cut for comfort): This one definetly took the longest of the crypto1 series, and I needed lots of help with it, but I did manage to get it eventually, the hint was pretty unhelpful, so I went on my own and tried all I could think of, my first attempt was base7 encoding, but it failed, after that I remembered the hint given in the challenge description, it was For crypto1c, start with "0" not "1". , rereading that helped me realize, it had to be Binary, so I thought of as many ways to get binary from this string. After doing everything that is shown above, I asked around, I ended up finding someone who was willing to help, we talked and I got some hints, over and over again,

## Concept

Original String (cut for comfort): This one definetly took the longest of the crypto1 series, and I needed lots of help with it, but I did manage to get it eventually, the hint was pretty unhelpful, so I went on my own and tried all I could think of, my first attempt was base7 encoding, but it failed, after that I remembered the hint given in the challenge description, it was For crypto1c, start with "0" not "1". , rereading that helped me realize, it had to be Binary, so I thought of as many ways to get binary from this string. After doing everything that is shown above, I asked around, I ended up finding someone who was willing to help, we talked and I got some hints, over and over again,

## Objective

Reproduce the documented solution for crypto1c and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution
- Solution (command 2)
- Solution (command 3)

## Tools

pycryptodome

## Phases

### exploitation: Solution

Original String (cut for comfort): This one definetly took the longest of the crypto1 series, and I needed lots of help with it, but I did manage to get it eventually, the hint was pretty unhelpful, so I went on my own and tried all I could think of, my first attempt was base7 encoding, but it failed, after that I remembered the hint given in the challenge description, it was For crypto1c, start with "0" not "1". , rereading that helped me realize, it had to be Binary, so I thought of as many wa

```text
from Crypto.Util.number import long_to_bytes

enc = "(HUGE DAMN NUMBER)"
result = ""
```

**Expected:** 1112211214131111212313122221112162121112411221322111216211211311416311321142112113222162222241132131133161122112141311112123131222211121632212141212331222211....
...
Last one of the basic batch. But is it compression, encoding, or encryption?

### exploitation: Solution (command 2)

Original String (cut for comfort): This one definetly took the longest of the crypto1 series, and I needed lots of help with it, but I did manage to get it eventually, the hint was pretty unhelpful, so I went on my own and tried all I could think of, my first attempt was base7 encoding, but it failed, after that I remembered the hint given in the challenge description, it was For crypto1c, start with "0" not "1". , rereading that helped me realize, it had to be Binary, so I thought of as many wa

Documented artifact:
for i in range(len(enc)):               # Looping through the big number, this is the reason I made it a
                                        # string, since it's easier to iterate over it this way.
    binary = '0' if i % 2 == 0 else '1' # Now the cool stuff starts! here I used a one liner to check
                                        # if the i (the index) is odd or even, this determines if our
                                        # binary number will be a 1 or a 0.
    result+=binary*int(enc[i])          # Now for the end, we append the binary number
                                        # to the string n times (n being our number)

**Expected:** 1112211214131111212313122221112162121112411221322111216211211311416311321142112113222162222241132131133161122112141311112123131222211121632212141212331222211....
...
Last one of the basic batch. But is it compression, encoding, or encryption?

### exploitation: Solution (command 3)

Original String (cut for comfort): This one definetly took the longest of the crypto1 series, and I needed lots of help with it, but I did manage to get it eventually, the hint was pretty unhelpful, so I went on my own and tried all I could think of, my first attempt was base7 encoding, but it failed, after that I remembered the hint given in the challenge description, it was For crypto1c, start with "0" not "1". , rereading that helped me realize, it had to be Binary, so I thought of as many wa

Documented artifact:
flag = long_to_bytes(int(result, 2)).decode("ASCII") 

print(flag)

**Expected:** 1112211214131111212313122221112162121112411221322111216211211311416311321142112113222162222241132131133161122112141311112123131222211121632212141212331222211....
...
Last one of the basic batch. But is it compression, encoding, or encryption?

## Source

- Repository: `jesusgavancho/writeups`
- Path: `cct2019/crypto1/crypto1c/README.md`
- Commit: `fe9a270b46baf7ba2b5065c8942a5ab1c2997a7c`
- URL: https://github.com/jesusgavancho/writeups/blob/fe9a270b46baf7ba2b5065c8942a5ab1c2997a7c/cct2019/crypto1/crypto1c/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
