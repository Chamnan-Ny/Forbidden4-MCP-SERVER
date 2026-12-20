# SideChannel picoCTF 2022 Solution - picoctf 2022 sidechannel

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-BDD21FDBE8192E24`
> Repository: url/picoctfsolutions-com-827d30ab7c
> Original path: https://picoctfsolutions.com/picoctf-2022-sidechannel
> Source: https://picoctfsolutions.com/picoctf-2022-sidechannel
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `general`
**Platform:** CTF Skills
**Difficulty:** 

## Description

A provided PIN checker binary validates an 8-digit code one character at a time. Because it returns more slowly for each correct digit, you can abuse the timing difference to recover the full PIN and then use it to obtain the flag from the remote service.

## Concept

A provided PIN checker binary validates an 8-digit code one character at a time. Because it returns more slowly for each correct digit, you can abuse the timing difference to recover the full PIN and then use it to obtain the flag from the remote service.

## Objective

Apply the documented picoctf 2022 sidechannel technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently reproduced or executed in a challenge environment.

## Indicators

- A provided PIN checker binary validates an 8-digit code one character at a time. Because it returns more slowly for each correct digit, you can abuse the timing difference to recov
- picoctf 2022 sidechannel

## Tools

wget, netcat, python, pwntools

## Phases

### analysis: Recognize picoctf 2022 sidechannel

A provided PIN checker binary validates an 8-digit code one character at a time. Because it returns more slowly for each correct digit, you can abuse the timing difference to recover the full PIN and then use it to obtain the flag from the remote service.

### exploitation: picoctf 2022 sidechannel

Apply the documented picoctf 2022 sidechannel technique with challenge-specific parameters and inspect the result.

```bash
wget
 https://artifacts.picoctf.net/c/74/pin_checker
```

### analysis: picoctf 2022 sidechannel (implementation 2)

Apply the documented picoctf 2022 sidechannel technique with challenge-specific parameters and inspect the result.

**Expected:** chmod
 +x
 pin_checker

### analysis: picoctf 2022 sidechannel (implementation 3)

Apply the documented picoctf 2022 sidechannel technique with challenge-specific parameters and inspect the result.

```bash
echo
 "11111111"
 |
 time
 ./pin_checker
```

## Source

- Repository: `url/picoctfsolutions-com-827d30ab7c`
- Path: `https://picoctfsolutions.com/picoctf-2022-sidechannel`
- Commit: ``
- URL: https://picoctfsolutions.com/picoctf-2022-sidechannel

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
