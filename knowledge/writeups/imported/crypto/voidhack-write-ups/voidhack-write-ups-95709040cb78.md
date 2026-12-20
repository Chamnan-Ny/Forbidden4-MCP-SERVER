# Kaspersky Industrial CTF Quals 2017.

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-5F319B7A73BFDB33`
> Repository: VoidHack/write-ups
> Original path: Kaspersky 2017/crypto/Security home cameras/README.md
> Source: https://github.com/VoidHack/write-ups/blob/d9f8d0114ebdbc43f7b8eb2a367d39aad396faba/Kaspersky%202017/crypto/Security%20home%20cameras/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `xor`
**Platform:** Kaspersky 2017
**Difficulty:** 

## Description

Category: Crypto Points: 300 Description: The smart home system has the function of remote monitoring of what is happening in the home and every few minutes sends pictures of the surveillance cameras to the owner of the house. You successfully intercepted the network traffic of this system, however, its creators took care of the security of their users data and encrypted the pictures. Decrypt the provided image and you will find the flag. secret_encrypted.png

## Concept

Category: Crypto Points: 300 Description: The smart home system has the function of remote monitoring of what is happening in the home and every few minutes sends pictures of the surveillance cameras to the owner of the house. You successfully intercepted the network traffic of this system, however, its creators took care of the security of their users data and encrypted the pictures. Decrypt the provided image and you will find the flag. secret_encrypted.png

## Objective

Reproduce the documented solution for Kaspersky Industrial CTF Quals 2017. and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Phases

### exploitation: Solution

Let's see at the PNG header. If we xor the header of this picture with it, we get only 255 bytes. Let's try to xor whole picture with this byte. Answer is here!

## Source

- Repository: `VoidHack/write-ups`
- Path: `Kaspersky 2017/crypto/Security home cameras/README.md`
- Commit: `d9f8d0114ebdbc43f7b8eb2a367d39aad396faba`
- URL: https://github.com/VoidHack/write-ups/blob/d9f8d0114ebdbc43f7b8eb2a367d39aad396faba/Kaspersky%202017/crypto/Security%20home%20cameras/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
