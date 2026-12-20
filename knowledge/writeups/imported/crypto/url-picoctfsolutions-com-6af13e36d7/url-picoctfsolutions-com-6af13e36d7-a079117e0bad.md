# AES-ABC picoCTF 2019 Solution

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-8F9B04DC321139DF`
> Repository: url/picoctfsolutions-com-6af13e36d7
> Original path: https://picoctfsolutions.com/picoctf-2019-aes-abc
> Source: https://picoctfsolutions.com/picoctf-2019-aes-abc
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `rsa`
**Platform:** picoCTF
**Difficulty:** 

## Description

They added a custom CBC-like chaining layer on top of AES-ECB: each encrypted block has the previous encrypted block added to it (mod 2^128). Undo the addition to strip the chaining, then ECB's pattern-preserving property makes the image readable. Setup Download the Python source and the encrypted PPM file. Read the source to understand the AES-ABC custom chaining.

## Concept

They added a custom CBC-like chaining layer on top of AES-ECB: each encrypted block has the previous encrypted block added to it (mod 2^128). Undo the addition to strip the chaining, then ECB's pattern-preserving property makes the image readable. Setup Download the Python source and the encrypted PPM file. Read the source to understand the AES-ABC custom chaining.

## Objective

Reproduce the documented solution for AES-ABC picoCTF 2019 Solution and recover the flag.

## Prerequisites

- AES DecryptorDecrypt AES-CBC, AES-GCM, AES-CTR, and AES-ECB ciphertexts with a known key and IV. Hex / base64 / UTF-8 inputs, AES-128/192/256, PKCS#7 padding.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Tools

python, strings, file

## Phases

### exploitation: Solution

Want to try it yourself first? The guided walkthrough reveals hints one step at a time. 1. Step 1Understand the AES-ABC chainingObservationThe provided Python defines a custom scheme: each ECB-encrypted block is added to the previous encrypted block, mod 2^128. That extra arithmetic layer is the whole puzzle, and reversing it does not require the AES key.The AES-ABC mode: encrypt each 16-byte block with AES-ECB, then add the previous encrypted block (mod UMAX = 2^128) to produce the output. To r

**Expected:** reveals hints one step at a time.

## Source

- Repository: `url/picoctfsolutions-com-6af13e36d7`
- Path: `https://picoctfsolutions.com/picoctf-2019-aes-abc`
- Commit: ``
- URL: https://picoctfsolutions.com/picoctf-2019-aes-abc

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
