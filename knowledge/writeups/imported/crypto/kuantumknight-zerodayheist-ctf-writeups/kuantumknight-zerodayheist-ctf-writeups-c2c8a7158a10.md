# 02 — Double Encode- AMRRISH ROSHAN

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-DCB6CD6844E75BBA`
> Repository: KuantumKnight/ZeroDayHeist_CTF_Writeups
> Original path: 02-double-encode.md
> Source: https://github.com/KuantumKnight/ZeroDayHeist_CTF_Writeups/blob/40f26f6d424b61daf51dc8da24390e54bd47e94a/02-double-encode.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** easy

## Description

The data has been encoded for safe transmission. Decode it to find the flag. A cryptography challenge involving multiple layers of encoding stacked on top of each other. The challenge title is a direct hint — "Double Encode" means the data has gone through an encoding step twice.

## Concept

The data has been encoded for safe transmission. Decode it to find the flag. A cryptography challenge involving multiple layers of encoding stacked on top of each other. The challenge title is a direct hint — "Double Encode" means the data has gone through an encoding step twice.

## Objective

Reproduce the documented solution for 02 — Double Encode- AMRRISH ROSHAN and recover the flag.

## Prerequisites

- CyberChef — multi-layer decode chain xxd — hex inspection base64 (CLI) — quick decode check

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Step 2 — First Decode
- Step 3 — Second Decode
- Recognising Double Encoding

## Tools

cyberchef

## Phases

### exploitation: Step 2 — First Decode

The first decoding step was applied. The resulting output was not plaintext — it still appeared encoded (wrong character set, suspicious patterns, wrong length). This is the "double encode" signal.

**Expected:** Input (Layer 2)  →  [Decode]  →  Output (Layer 1, still encoded)

### exploitation: Step 3 — Second Decode

The second decoding pass was applied to the intermediate result: The final decoded output revealed the flag.

**Expected:** Output (Layer 1)  →  [Decode]  →  Plaintext flag

### analysis: Recognising Double Encoding

When you decode something and the result still "looks wrong" — non-printable characters, unexpected character sets, or a pattern that doesn't resolve to English text — assume another layer is present. Common double-encoding stacks in CTFs:

Documented artifact:
Hex → Hex          (hex-encoded hex)
Base64 → Base64    (base64 of base64)
Hex → Base64       (hex-encoded base64)
Base64 → Hex       (base64 of hex string)
ROT13 → Base64     (ROT13 applied after base64)

## Lessons Learned

- Never assume a challenge has only one encoding layer just because the title says "encode" (singular).
- In CTFs, double encode = two layers, but encode alone can mean anything from 1 to 5+ layers.
- Lesson: When decoded output looks garbled, don't stop — keep peeling layers.

## Source

- Repository: `KuantumKnight/ZeroDayHeist_CTF_Writeups`
- Path: `02-double-encode.md`
- Commit: `40f26f6d424b61daf51dc8da24390e54bd47e94a`
- URL: https://github.com/KuantumKnight/ZeroDayHeist_CTF_Writeups/blob/40f26f6d424b61daf51dc8da24390e54bd47e94a/02-double-encode.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
