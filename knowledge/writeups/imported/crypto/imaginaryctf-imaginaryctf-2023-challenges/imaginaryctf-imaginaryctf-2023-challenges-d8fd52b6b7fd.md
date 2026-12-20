# Imaginary Casino

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-7AE57B92C4C419B4`
> Repository: ImaginaryCTF/ImaginaryCTF-2023-Challenges
> Original path: Crypto/imaginary_casino/README.md
> Source: https://github.com/ImaginaryCTF/ImaginaryCTF-2023-Challenges/blob/4a1b779026c3b69a71bef1c8c29eb2e9f8dbee7e/Crypto/imaginary_casino/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** ImaginaryCTF 2023 Challenges
**Difficulty:** 

## Description

Immerse yourself in the captivating simplicity of Imaginary Casino, where a single game of coin flip becomes a thrilling quantum experience. Powered by a quantum-secure random number generator, every flip is truly unpredictable, ensuring an unparalleled level of fairness and excitement.

## Concept

Immerse yourself in the captivating simplicity of Imaginary Casino, where a single game of coin flip becomes a thrilling quantum experience. Powered by a quantum-secure random number generator, every flip is truly unpredictable, ensuring an unparalleled level of fairness and excitement.

## Objective

Reproduce the documented solution for Imaginary Casino and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Phases

### exploitation: Solution

solve.py There are two supersingular curves $C_1$ and $C_2$ connected by a known isogeny $L$ (leet) by $C_2=[L]C_1$, which is public parameters of the RNG. The RNG itself has two states $l,r$ internally. Denote the initial state as $l_0, r_0$, then it will update the state when next() is called by $$ \<REDACTED_FLAG> l_i&=r_{i-1} \\ r_i&=H([r_{i-1}][l_{i-1}]C_1) \<REDACTED_FLAG> $$ next() will return $s_i=[l_i][r_i]C_2$ as the random output, then it will drop the top 12 bits of $s_i$ and use the rem

**Expected:** return $s_i=[l_i][r_i]C_2$ as the random output, then it will drop the top 12 bits of $s_i$ and use the remaining bits as the random output.

## Source

- Repository: `ImaginaryCTF/ImaginaryCTF-2023-Challenges`
- Path: `Crypto/imaginary_casino/README.md`
- Commit: `4a1b779026c3b69a71bef1c8c29eb2e9f8dbee7e`
- URL: https://github.com/ImaginaryCTF/ImaginaryCTF-2023-Challenges/blob/4a1b779026c3b69a71bef1c8c29eb2e9f8dbee7e/Crypto/imaginary_casino/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
