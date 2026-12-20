# Curvy

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-8684E94EE7901787`
> Repository: ept-team/equinor-ctf-2025
> Original path: writeups/crypto/Curvy/bwnFools/README.md
> Source: https://github.com/ept-team/equinor-ctf-2025/blob/98ff144e0fb6b99be4d85ddb6eaa17aa6a81568d/writeups/crypto/Curvy/bwnFools/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `rsa`
**Platform:** Equinor CTF 2025
**Difficulty:** 

## Description

I have previously been into a lot of applied cryptography when RSA was the industry standard, but when we slowly shifted towards elliptic curves I kinda jumped off the bandwagon. Since I have never before dived into the details of elliptic curve cryptography this challenge was an excellent opportunity to learn something about elliptic curves and their weaknesses. The README tells me that the supplied scripts are meant to be run with SageMath. I have no previous knowledge about this program, so I quickly decided to get some help with the syntax and possible functions from Claude. But before consulting Claude I wanted to see what was actually happening in the source code to be able to get a gr

## Concept

I have previously been into a lot of applied cryptography when RSA was the industry standard, but when we slowly shifted towards elliptic curves I kinda jumped off the bandwagon. Since I have never before dived into the details of elliptic curve cryptography this challenge was an excellent opportunity to learn something about elliptic curves and their weaknesses. The README tells me that the supplied scripts are meant to be run with SageMath. I have no previous knowledge about this program, so I quickly decided to get some help with the syntax and possible functions from Claude. But before consulting Claude I wanted to see what was actually happening in the source code to be able to get a gr

## Objective

Reproduce the documented solution for Curvy and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Part 2

## Tools

curl, python, sage

## Phases

### analysis: Part 2

Part 2 of this challenge contains a new set of parameters and we again have to get backwards from the output to find the flag. But this time we are multiplying the numbers, making it much more difficult to get back to the original flag. There is a hint in the text implying that there is some sort of strange parameters that could help us. To solve the problem P = G * flag, given P and G, we have to look at algorithms for solving the discrete logarithm problem. Using large prime factors this probl

```bash
curl -L -O "https://github.com/conda-forge/miniforge/releases/latest/download/Miniforge3-$(uname)-$(uname -m).sh"
bash Miniforge3-$(uname)-$(uname -m).sh
eval "$(~/miniforge3/bin/conda shell.bash hook)"
conda create -n sage sage python=3.11
conda activate sage
```

**Expected:** output to find the flag.

## Source

- Repository: `ept-team/equinor-ctf-2025`
- Path: `writeups/crypto/Curvy/bwnFools/README.md`
- Commit: `98ff144e0fb6b99be4d85ddb6eaa17aa6a81568d`
- URL: https://github.com/ept-team/equinor-ctf-2025/blob/98ff144e0fb6b99be4d85ddb6eaa17aa6a81568d/writeups/crypto/Curvy/bwnFools/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
