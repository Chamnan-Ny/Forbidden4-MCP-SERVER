# C0llide

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-2D165F71EEDBF56C`
> Repository: apoirrier/CTFs-writeups
> Original path: AwesomeCTF2020/Web/C0llide.md
> Source: https://github.com/apoirrier/CTFs-writeups/blob/ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc/AwesomeCTF2020/Web/C0llide.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `path_traversal`
**Platform:** AwesomeCTF 2020
**Difficulty:** 

## Description

For this challenge, we may post data to the getflag endpoint, with two inputs one and two. To get the flag back, those two inputs must collide under an unknown hash function. Another requirement is that our inputs should have the same length. As our inputs are salted, it will be difficult to find in reasonable time a real collision.

## Concept

Reproduce the documented solution for C0llide and recover the flag.

## Objective

Reproduce the documented solution for C0llide and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed.

## Indicators

- Solution

## Tools

strings

## Phases

### exploitation: Solution

Therefore we attack the javascript code itself. There are two checks performed to validate our inputs: one.length !== two.length one === two If one of them is true, then we get an error message. Otherwise, the following code check if this is a collision: Here we can therefore exploit the javascript simplifications, as we can input integers for instance, which once concatenated with a string will be cast as a string. However === checks also the type, so if we input '1' and 1 (the first is a strin

```javascript
one = customhash.hash(secret_key + one)
two = customhash.hash(secret_key + two)
if (one == two) ...
```

## Source

- Repository: `apoirrier/CTFs-writeups`
- Path: `AwesomeCTF2020/Web/C0llide.md`
- Commit: `ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc`
- URL: https://github.com/apoirrier/CTFs-writeups/blob/ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc/AwesomeCTF2020/Web/C0llide.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
