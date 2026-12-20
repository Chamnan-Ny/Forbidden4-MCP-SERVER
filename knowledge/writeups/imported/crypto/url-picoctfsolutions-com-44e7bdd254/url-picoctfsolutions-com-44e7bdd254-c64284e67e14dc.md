# Scrambled: RSA picoCTF 2021 Solution - picoctf 2021 scrambled rsa

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-74D099B29887A677`
> Repository: url/picoctfsolutions-com-44e7bdd254
> Original path: https://picoctfsolutions.com/picoctf-2021-scrambled-rsa
> Source: https://picoctfsolutions.com/picoctf-2021-scrambled-rsa
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `rsa`
**Platform:** CTF Skills
**Difficulty:** 

## Description

RSA with a twist. The service encrypts the flag and will encrypt anything you send it, but it scrambles the output. The vulnerability is not in the key - it is in how the message is broken up before encryption.

## Concept

RSA with a twist. The service encrypts the flag and will encrypt anything you send it, but it scrambles the output. The vulnerability is not in the key - it is in how the message is broken up before encryption.

## Objective

Apply the documented picoctf 2021 scrambled rsa technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently reproduced or executed in a challenge environment.

## Indicators

- RSA with a twist. The service encrypts the flag and will encrypt anything you send it, but it scrambles the output. The vulnerability is not in the key - it is in how the message i
- picoctf 2021 scrambled rsa

## Tools

netcat, pwntools

## Phases

### analysis: Recognize picoctf 2021 scrambled rsa

RSA with a twist. The service encrypts the flag and will encrypt anything you send it, but it scrambles the output. The vulnerability is not in the key - it is in how the message is broken up before encryption.

### exploitation: picoctf 2021 scrambled rsa

Apply the documented picoctf 2021 scrambled rsa technique with challenge-specific parameters and inspect the result.

```bash
nc
 mercury.picoctf.net
```

### analysis: picoctf 2021 scrambled rsa (implementation 2)

Apply the documented picoctf 2021 scrambled rsa technique with challenge-specific parameters and inspect the result.

```bash
pip3
 install
 pwntools
```

## Source

- Repository: `url/picoctfsolutions-com-44e7bdd254`
- Path: `https://picoctfsolutions.com/picoctf-2021-scrambled-rsa`
- Commit: ``
- URL: https://picoctfsolutions.com/picoctf-2021-scrambled-rsa

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
