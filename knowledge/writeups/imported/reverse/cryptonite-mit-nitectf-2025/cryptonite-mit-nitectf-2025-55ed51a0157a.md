# Attention Is All You Need

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-83093AEC16C024BC`
> Repository: Cryptonite-MIT/niteCTF-2025
> Original path: rev/attention_is_all_you_need/solution/README.md
> Source: https://github.com/Cryptonite-MIT/niteCTF-2025/blob/4843a9002bdabb7897a5a3d6ec8e225999dabf55/rev/attention_is_all_you_need/solution/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** NiteCTF 2025
**Difficulty:** 

## Description

This challenge involves reversing a CUDA-enabled binary that implements a transformer-style forward pass. The goal is to extract encrypted model weights, reconstruct the forward function, and reproduce the inference logic in order to recover the flag. The solution combines dynamic debugging, static analysis, and model reconstruction, ultimately reimplementing the inference pipeline and decoding the output using standard sequence search techniques.

## Concept

This challenge involves reversing a CUDA-enabled binary that implements a transformer-style forward pass. The goal is to extract encrypted model weights, reconstruct the forward function, and reproduce the inference logic in order to recover the flag. The solution combines dynamic debugging, static analysis, and model reconstruction, ultimately reimplementing the inference pipeline and decoding the output using standard sequence search techniques.

## Objective

Reproduce the documented solution for Attention Is All You Need and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 5. Reconstructing the Forward Pass

## Tools

python, gdb, ida

## Phases

### recon: 5. Reconstructing the Forward Pass

By combining: Decompiled host-side logic (IDA) PTX-level kernel semantics Extracted decrypted weights …the entire forward function was reconstructed, matching a simplified transformer inference pipeline: Embedding Multi-head attention Linear projections Output logits computation

## Source

- Repository: `Cryptonite-MIT/niteCTF-2025`
- Path: `rev/attention_is_all_you_need/solution/README.md`
- Commit: `4843a9002bdabb7897a5a3d6ec8e225999dabf55`
- URL: https://github.com/Cryptonite-MIT/niteCTF-2025/blob/4843a9002bdabb7897a5a3d6ec8e225999dabf55/rev/attention_is_all_you_need/solution/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
