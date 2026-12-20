# Break It

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-EAD2EC47B01CADA4`
> Repository: siunam321/CTF-Writeups
> Original path: TryHackMe/Break-It/README.md
> Source: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/TryHackMe/Break-It/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** TryHackMe
**Difficulty:** 

## Description

1. It's a base32 encoded string. We can use base32 to decode that: 2. It seems to me that this is a base64 encoded string. We can use base64 to decode this: Double encoded? Another base32. We can pipe (|) the base64 decoded output to base32: 3. It's a base32 encoded string. We got a base58 string. This time we got a hexadecimal string. We can use xxd to convert to string: base64 again. Got it! 4. For the sake of simplicity, I'll use CyberChef to decode that: Output: that_is_a_lot_of_bases 5. Again, copy and paste it to CyberChef: Ahh... CyberChef Magic recipe won't do it. Let's do it manually: First, It's a base32 string. This looks like a base85 string, as it has much more special characters. This time it's a base10 string. Counting from 1 to 10: This is a hexadecimal string, or base16: Maybe it's a base91? I'll use dcode.fr to decode that: This looks like base58: hexadecimal: base64: b

## Concept

1. It's a base32 encoded string. We can use base32 to decode that: 2. It seems to me that this is a base64 encoded string. We can use base64 to decode this: Double encoded? Another base32. We can pipe (|) the base64 decoded output to base32: 3. It's a base32 encoded string. We got a base58 string. This time we got a hexadecimal string. We can use xxd to convert to string: base64 again. Got it! 4. For the sake of simplicity, I'll use CyberChef to decode that: Output: that_is_a_lot_of_bases 5. Again, copy and paste it to CyberChef: Ahh... CyberChef Magic recipe won't do it. Let's do it manually: First, It's a base32 string. This looks like a base85 string, as it has much more special characters. This time it's a base10 string. Counting from 1 to 10: This is a hexadecimal string, or base16: Maybe it's a base91? I'll use dcode.fr to decode that: This looks like base58: hexadecimal: base64: b

## Objective

Reproduce the documented solution for Break It and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Background

## Tools

file, cyberchef, dcode

## Phases

### analysis: Background

Can you break the code? Difficulty: Medium Overall difficulty for me: Medium

**Expected:** This challenge requires the basic knowledge of base decoding/encoding.

## Source

- Repository: `siunam321/CTF-Writeups`
- Path: `TryHackMe/Break-It/README.md`
- Commit: `da3d58ac75cd60100efc9c824c55750688cd238e`
- URL: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/TryHackMe/Break-It/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
