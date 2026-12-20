# 11

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-BEDE339F368B6F9B`
> Repository: apoirrier/CTFs-writeups
> Original path: HouseplantCTF2020/Crypto/11.md
> Source: https://github.com/apoirrier/CTFs-writeups/blob/ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc/HouseplantCTF2020/Crypto/11.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** HouseplantCTF 2020
**Difficulty:** 

## Description

I wrote a quick script, would you like to read it? - Delphine (doorbell rings) delphine: Jess, I heard you've been stressed, you should know I'm always ready to help! Jess: Did you make something? I'm hungry... Delphine: Of course! Fresh from the bakery, I wanted to give you something, after all, you do so much to help me all the time! Jess: Aww, thank you, Delphine! Wow, this bread smells good. How is the bakery? Delphine: Lots of customers and positive reviews, all thanks to the mention in rtcp! Jess: I am really glad it's going well! During the weekend, I will go see you guys. You know how much I really love your amazing black forest cakes. Delphine: Well, you know that you can get a free slice anytime you want. (doorbell rings again) Jess: Oh, that must be Vihan, we're discussing some important details for rtcp. Delphine: sounds good, I need to get back to the bakery! Jess: Thank you

## Concept

Reproduce the documented solution for 11 and recover the flag.

## Objective

Reproduce the documented solution for 11 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- Solution

## Tools

python

## Phases

### exploitation: Solution

By Googling A Series of Unfortunate Events cipher, we discover Sebald Code. The description: The beginning of a coded passage is signaled by the ringing, or mention of the ringing, of a bell. The first word to come after this signal is the first word of the coded message. Every eleventh word after this first word is another part of the coded message, making it so that ten uncoded words fall between every coded word. This pattern continues until the first bell stops ringing, a second bell rings,

```python
with open("11.txt", "r") as f:
    s = f.read()

split = s.replace("\n", " ").split(" ")
for j in range(11):
    for i in range(0, len(split)-j, 11):
        print(split[i+j], end=" ")
    print()
```

**Expected:** outputs I'm hungry.

## Source

- Repository: `apoirrier/CTFs-writeups`
- Path: `HouseplantCTF2020/Crypto/11.md`
- Commit: `ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc`
- URL: https://github.com/apoirrier/CTFs-writeups/blob/ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc/HouseplantCTF2020/Crypto/11.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
