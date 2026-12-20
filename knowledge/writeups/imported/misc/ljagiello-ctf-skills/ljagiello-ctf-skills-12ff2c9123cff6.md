# CTF Misc - Games, VMs & Constraint Solving (Part 4) - Bytebeat Synth Code Recognition for Hidden Audio (RITSEC 2018)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-638128C82BA8EFB4`
> Repository: ljagiello/ctf-skills
> Original path: ctf-misc/games-and-vms-4.md
> Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-misc/games-and-vms-4.md#xslt-as-turing-complete-vm-for-binary-search-35c3-2018
> License: MIT
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** CTF Skills
**Difficulty:** 

## Description

Challenge ships shredded 1-pixel columns of a QR code. Instead of brute-forcing 21! permutations, anchor on QR invariants: the three finder patterns, the timing pattern between them, the fixed dark module, and the 15-bit format string at column 8 has only 32 valid values (EC level × mask pattern). Filter slices by structural constraints, then permute only the remaining few.

## Concept

Challenge ships shredded 1-pixel columns of a QR code. Instead of brute-forcing 21! permutations, anchor on QR invariants: the three finder patterns, the timing pattern between them, the fixed dark module, and the 15-bit format string at column 8 has only 32 valid values (EC level × mask pattern). Filter slices by structural constraints, then permute only the remaining few.

## Objective

Apply the documented QR Code Reassembly from Format-String Structural Constraints (Square CTF 2018) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently reproduced or executed in a challenge environment.

## Indicators

- Challenge only executes XSLT templates. , with recursion, and form a full Turing-complete runtime with a stack. Encode a binary-search oracle: elements hold the stack, elements are
- XSLT as Turing-Complete VM for Binary Search (35C3 2018)
- Challenge asserts x !== x + 1. For x = Number.MAX_SAFE_INTEGER + 1 === 9007199254740992, IEEE 754 rounding makes x + 1 === x true, so the assertion passes and the check is bypassed
- JavaScript MAX SAFE INTEGER Successor Equality (35C3 2018)
- Challenge DSL only exposes comparisons against a secret value. Convert it into a full oracle by subtracting decreasing powers of two (2^30, 2^29, ..., 2^0) from an initial guess, a
- Binary Search Oracle in Comparison-Only DSL (35C3 2018)
- Server evaluates eval of a user-supplied snippet with a tight timeout. Wrap the payload in if charAt(FLAG, pos) == '?' then pause(10000) end — correct characters hang until the tim
- Blind SQLi via Script-Engine Timeout Error (35C3 2018)
- Server asks for the next term in a mathematical sequence. Automate the lookup: query https://oeis.org/search?q=1,1,2,5,14, parse the first result with pyquery, extract the Next ter
- OEIS Sequence Lookup Automation for Recurrence Puzzles (X-MAS CTF 2018)
- Challenge ships shredded 1-pixel columns of a QR code. Instead of brute-forcing 21! permutations, anchor on QR invariants: the three finder patterns, the timing pattern between the
- QR Code Reassembly from Format-String Structural Constraints (Square CTF 2018)
- Challenge asks for the N-th term of a recurrence a_{n+1} = f(a_n, a_{n-1}) with N up to 10^12. Naive iteration is impossible. Write the update as a 2×2 matrix product [a_{n+1}; a_n
- Matrix Exponentiation for Fibonacci-Like Recurrence (Pwn2Win 2018)
- A proof-of-work handshake asks how many ways a frog can reach step N if it can jump 1, 2, or 3 steps. That is f(N) = f(N-1) + f(N-2) + f(N-3) — the Tribonacci sequence. Precompute
- Tribonacci Recurrence for Frog Jump Counting (FireShell 2019)
- A CAPTCHA generates math expressions with a random glyph font and rerenders every 5 seconds. Full-window screenshots via Selenium feed Tesseract OCR; clean up Tesseract's common co
- Selenium + Tesseract for Dynamic Font CAPTCHA (Square CTF 2018)
- Recognise the three most common esolangs stacked together: Brainfuck source outputs a YouTube URL, the video's thumbnail border is a Piet program whose execution prints the flag. U
- Brainfuck Decodes Piet Image URL — Multi-Layer Polyglot (RITSEC 2018)
- A short C-like one-liner is bytebeat — a generative music format where t is a monotonic sample counter. Paste into an online interpreter (http://wry.me/bytebeat/) to hear it; the r
- Bytebeat Synth Code Recognition for Hidden Audio (RITSEC 2018)

## Tools

python, strings

## Phases

### analysis: Recognize Bytebeat Synth Code Recognition for Hidden Audio (RITSEC 2018)

A short C-like one-liner is bytebeat — a generative music format where t is a monotonic sample counter. Paste into an online interpreter (http://wry.me/bytebeat/) to hear it; the resulting tune is a recognizable song whose title is the flag.

### exploitation: Bytebeat Synth Code Recognition for Hidden Audio (RITSEC 2018)

Apply the documented bytebeat synth code recognition for hidden audio (ritsec 2018) technique with challenge-specific parameters and inspect the result.

```c
/* Bytebeat example: output byte = low 8 bits of this expression */
(t * ((t >> 12 | t >> 8) & 63 & t >> 4))
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-misc/games-and-vms-4.md`
- Commit: `b616f89fcc3ffe8a40fbb086429a3db2a3df0b32`
- URL: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-misc/games-and-vms-4.md#xslt-as-turing-complete-vm-for-binary-search-35c3-2018
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-misc/games-and-vms-4.md
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-misc/games-and-vms-4.md#javascript-max-safe-integer-successor-equality-35c3-2018
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-misc/games-and-vms-4.md#binary-search-oracle-in-comparison-only-dsl-35c3-2018
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-misc/games-and-vms-4.md#blind-sqli-via-script-engine-timeout-error-35c3-2018
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-misc/games-and-vms-4.md#oeis-sequence-lookup-automation-for-recurrence-puzzles-x-mas-ctf-2018
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-misc/games-and-vms-4.md#qr-code-reassembly-from-format-string-structural-constraints-square-ctf-2018
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-misc/games-and-vms-4.md#matrix-exponentiation-for-fibonacci-like-recurrence-pwn2win-2018
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-misc/games-and-vms-4.md#tribonacci-recurrence-for-frog-jump-counting-fireshell-2019
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-misc/games-and-vms-4.md#selenium-tesseract-for-dynamic-font-captcha-square-ctf-2018
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-misc/games-and-vms-4.md#brainfuck-decodes-piet-image-url-multi-layer-polyglot-ritsec-2018
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-misc/games-and-vms-4.md#bytebeat-synth-code-recognition-for-hidden-audio-ritsec-2018

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
