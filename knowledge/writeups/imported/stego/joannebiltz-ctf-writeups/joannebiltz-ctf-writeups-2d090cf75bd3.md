# Fetching Secrets (stego)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-294F4ECEA9540A12`
> Repository: JoanneBiltz/CTF-Writeups
> Original path: 2023_deadface_ctf/stego_fetching_secrets/README.md
> Source: https://github.com/JoanneBiltz/CTF-Writeups/blob/e31e2bc42087a4887929291f1e6dbcc2c3ed5b4c/2023_deadface_ctf/stego_fetching_secrets/README.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: steganography

**Category:** `steganography`
**Subcategory:** `general`
**Platform:** 2023 Deadface CTF
**Difficulty:** 

## Description

This image was found on Ghost Town. Looks like one of DEADFACE’s newest members is new to steganography. See if you can find any hidden information in this image. Knowing information about the image may help to reveal the flag. You are given a .jpg file.

## Concept

This image was found on Ghost Town. Looks like one of DEADFACE’s newest members is new to steganography. See if you can find any hidden information in this image. Knowing information about the image may help to reveal the flag. You are given a .jpg file.

## Objective

Reproduce the documented solution for Fetching Secrets (stego) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Tools

file

## Phases

### exploitation: Solution

I tried all of the usual stego tools but haven't found anything. Did a little googling and ran across stegseek. stegseek cyberdog.jpg /usr/share/wordlists/rockyou.txt The password is kira

## Source

- Repository: `JoanneBiltz/CTF-Writeups`
- Path: `2023_deadface_ctf/stego_fetching_secrets/README.md`
- Commit: `e31e2bc42087a4887929291f1e6dbcc2c3ed5b4c`
- URL: https://github.com/JoanneBiltz/CTF-Writeups/blob/e31e2bc42087a4887929291f1e6dbcc2c3ed5b4c/2023_deadface_ctf/stego_fetching_secrets/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
