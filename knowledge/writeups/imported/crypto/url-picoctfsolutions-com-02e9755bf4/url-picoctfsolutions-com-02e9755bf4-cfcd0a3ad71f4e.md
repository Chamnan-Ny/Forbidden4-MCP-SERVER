# New Caesar picoCTF 2021 Solution - picoctf 2021 new caesar

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-1A9A13E8652B45CF`
> Repository: url/picoctfsolutions-com-02e9755bf4
> Original path: https://picoctfsolutions.com/picoctf-2021-new-caesar
> Source: https://picoctfsolutions.com/picoctf-2021-new-caesar
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `classical_ciphers`
**Platform:** CTF Skills
**Difficulty:** 

## Description

We found a brand new type of encryption. Can you break it? The ciphertext is: kjlijdliljhdjdhfkfkhhjkkhhkihlhnhghekfhmhjhkhfhekfkkkjkghghjhlhghmhhhfkikfkfhm

## Concept

We found a brand new type of encryption. Can you break it? The ciphertext is: kjlijdliljhdjdhfkfkhhjkkhhkihlhnhghekfhmhjhkhfhekfkkkjkghghjhlhghmhhhfkikfkfhm

## Objective

Apply the documented picoctf 2021 new caesar technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently reproduced or executed in a challenge environment.

## Indicators

- We found a brand new type of encryption. Can you break it? The ciphertext is: kjlijdliljhdjdhfkfkhhjkkhhkihlhnhghekfhmhjhkhfhekfkkkjkghghjhlhghmhhhfkikfkfhm
- picoctf 2021 new caesar

## Tools

wget, python

## Phases

### analysis: Recognize picoctf 2021 new caesar

We found a brand new type of encryption. Can you break it? The ciphertext is: kjlijdliljhdjdhfkfkhhjkkhhkihlhnhghekfhmhjhkhfhekfkkkjkghghjhlhghmhhhfkikfkfhm

### exploitation: picoctf 2021 new caesar

Apply the documented picoctf 2021 new caesar technique with challenge-specific parameters and inspect the result.

```bash
wget
 
/new_caesar.py
```

### analysis: picoctf 2021 new caesar (implementation 2)

Apply the documented picoctf 2021 new caesar technique with challenge-specific parameters and inspect the result.

```bash
python3
-
c
"ct='kjlijdliljhdjdhfkfkhhjkkhhkihlhnhghekfhmhjhkhfhekfkkkjkghghjhlhghmhhhfkikfkfhm'; print(sorted(set(ct)))"
```

## Source

- Repository: `url/picoctfsolutions-com-02e9755bf4`
- Path: `https://picoctfsolutions.com/picoctf-2021-new-caesar`
- Commit: ``
- URL: https://picoctfsolutions.com/picoctf-2021-new-caesar

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
