# Flagchecker

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-F00DA4E11258ECC2`
> Repository: ept-team/equinor-ctf-2025
> Original path: writeups/reversing/FlagChecker/enso/README.md
> Source: https://github.com/ept-team/equinor-ctf-2025/blob/98ff144e0fb6b99be4d85ddb6eaa17aa6a81568d/writeups/reversing/FlagChecker/enso/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** Equinor CTF 2025
**Difficulty:** 

## Description

Public equinor ctf 2025 write-up for Flagchecker.

## Concept

Public equinor ctf 2025 write-up for Flagchecker.

## Objective

Reproduce the documented solution for Flagchecker and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2

## Tools

strings, file, cyberchef, dcode

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

**Expected:** This function loops through each letter and first checks if it is lower than the hex value of the ascii character 'A' or higher than 'Z' it does nothing with the letter. Otherwise it adds 0x11(17) + i to the letter and does some other arithmetic to the letter. To me this looks almost like a Caesar Cipher, just that it also adds the index of the letter to the new value. So the first letter is shifted 17 slots up the alphabet, the next 18, then 19 and so on. The reason the code subtracts 0x41 from the letter is to handle overflows. If we operate on the range of number 0-25 instead of 65-90 we can use the mod (%) operator to handle situations when the letter is shifted past Z. This is useful to know when we create our decode function. 

The `decode()` function then must shift the first letter 17 slots down the alphabet, the second 18, then 19 etc. When subtracting we cannot use the mod operator because we might go past 0 so we can just as well stay in the 65-90 range. If we end up below 65, we just add 0x1a (26) to get into the ascii alphabet range again. Notice that the counter `i` might get large on long strings so we need to make sure that we don't subtract more than 25. To solve t

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

Documented artifact:
Running this with the parameter `<REDACTED_FLAG>` gives us `<REDACTED_FLAG>`

There might be a way to solve this exercise quickly by using CyberChef or dcode.fr but I didn't investigate that.

## References
- [Binary ninja](https://binary.ninja/)
- [Caesar Cipher](https://en.wikipedia.org/wiki/Caesar_cipher)
- [CyberChef](https://cyberchef.io)
- [dcode](https://dcode.fr)

---
   Made with ❤️ by Ensō

## Source

- Repository: `ept-team/equinor-ctf-2025`
- Path: `writeups/reversing/FlagChecker/enso/README.md`
- Commit: `98ff144e0fb6b99be4d85ddb6eaa17aa6a81568d`
- URL: https://github.com/ept-team/equinor-ctf-2025/blob/98ff144e0fb6b99be4d85ddb6eaa17aa6a81568d/writeups/reversing/FlagChecker/enso/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
