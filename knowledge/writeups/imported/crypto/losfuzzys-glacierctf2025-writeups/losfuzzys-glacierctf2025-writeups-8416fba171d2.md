# Hypercube Solution

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-E6278E5D6B6AFDEE`
> Repository: LosFuzzys/GlacierCTF2025_writeups
> Original path: crypto/hypercube/solution/WRITEUP.md
> Source: https://github.com/LosFuzzys/GlacierCTF2025_writeups/blob/ee0cb9a353191591eb6ca5af1d81dcc05e15ab94/crypto/hypercube/solution/WRITEUP.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `aes`
**Platform:** Unknown
**Difficulty:** 

## Description

The challenge provides a block cipher (really a PRF, since decryption is not possible) that is built by xoring 3 rounds of Ascon, 1 round of AES, 2 rounds of the SHA256 compression function (without feed-forward), 2 rounds of SKINNY-128. The challenge prompts once for up to 512 input blocks and provides the corresponding output. Then the attacker has to recover the secret key and send it to get the flag

## Concept

The challenge provides a block cipher (really a PRF, since decryption is not possible) that is built by xoring 3 rounds of Ascon, 1 round of AES, 2 rounds of the SHA256 compression function (without feed-forward), 2 rounds of SKINNY-128. The challenge prompts once for up to 512 input blocks and provides the corresponding output. Then the attacker has to recover the secret key and send it to get the flag

## Objective

Reproduce the documented solution for Hypercube Solution and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution Script

## Tools

python, sage

## Phases

### exploitation: Solution Script

To run the solution use (note the --release otherwise you will need to wait longer) The solution script internally calls ./matrix_kernel_helper.py and ./matrix_solve_helper.py. These both need sage; on my machine i set the shebang to #!/usr/bin/env sage -python, but you might need to change it to #!/usr/bin/env python depending on how your sage is packaged.

```bash
cargo run --release
```

## Source

- Repository: `LosFuzzys/GlacierCTF2025_writeups`
- Path: `crypto/hypercube/solution/WRITEUP.md`
- Commit: `ee0cb9a353191591eb6ca5af1d81dcc05e15ab94`
- URL: https://github.com/LosFuzzys/GlacierCTF2025_writeups/blob/ee0cb9a353191591eb6ca5af1d81dcc05e15ab94/crypto/hypercube/solution/WRITEUP.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
