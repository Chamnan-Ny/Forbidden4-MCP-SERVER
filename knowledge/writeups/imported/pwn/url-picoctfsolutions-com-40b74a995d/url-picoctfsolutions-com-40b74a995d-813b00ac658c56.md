# solfire picoCTF 2022 Solution - picoctf 2022 solfire

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-1B11A74EEAE81E36`
> Repository: url/picoctfsolutions-com-40b74a995d
> Original path: https://picoctfsolutions.com/picoctf-2022-solfire
> Source: https://picoctfsolutions.com/picoctf-2022-solfire
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `general`
**Platform:** CTF Skills
**Difficulty:** 

## Description

A Solana challenge. You are given a raw on-chain BPF program (written against the bare solana_program interface, not Anchor) plus a harness that loads the target, funds accounts, and runs your own solver program against it. End with more lamports than you started with and the harness prints the flag.

## Concept

A Solana challenge. You are given a raw on-chain BPF program (written against the bare solana_program interface, not Anchor) plus a harness that loads the target, funds accounts, and runs your own solver program against it. End with more lamports than you started with and the harness prints the flag.

## Objective

Apply the documented picoctf 2022 solfire technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently reproduced or executed in a challenge environment.

## Indicators

- A Solana challenge. You are given a raw on-chain BPF program (written against the bare solana_program interface, not Anchor) plus a harness that loads the target, funds accounts, a
- picoctf 2022 solfire

## Tools

curl

## Phases

### analysis: Recognize picoctf 2022 solfire

A Solana challenge. You are given a raw on-chain BPF program (written against the bare solana_program interface, not Anchor) plus a harness that loads the target, funds accounts, and runs your own solver program against it. End with more lamports than you started with and the harness prints the flag.

### exploitation: picoctf 2022 solfire

Apply the documented picoctf 2022 solfire technique with challenge-specific parameters and inspect the result.

```bash
sh
 -c
 '$(curl -sSfL https://release.anza.xyz/stable/install)'
```

### analysis: picoctf 2022 solfire (implementation 2)

Apply the documented picoctf 2022 solfire technique with challenge-specific parameters and inspect the result.

```bash
cat
 src/lib.rs
        # the vulnerable program
```

### analysis: picoctf 2022 solfire (implementation 3)

Apply the documented picoctf 2022 solfire technique with challenge-specific parameters and inspect the result.

```bash
cat
 solve/src/lib.rs
  # the harness that invokes your solver
```

## Source

- Repository: `url/picoctfsolutions-com-40b74a995d`
- Path: `https://picoctfsolutions.com/picoctf-2022-solfire`
- Commit: ``
- URL: https://picoctfsolutions.com/picoctf-2022-solfire

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
