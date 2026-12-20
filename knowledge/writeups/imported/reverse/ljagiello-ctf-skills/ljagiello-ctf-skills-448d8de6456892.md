# CTF Reverse - Emulation and Side-Channel Tooling - LD PRELOAD time() Freeze for Deterministic Analysis (EKOPARTY 2017)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-5390553EB1FA40FA`
> Repository: ljagiello/ctf-skills
> Original path: ctf-reverse/tools-emulation.md
> Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-reverse/tools-emulation.md#triton-dynamic-symbolic-execution
> License: MIT
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `obfuscation`
**Platform:** CTF Skills
**Difficulty:** 

## Description

Override time() via LD_PRELOAD to return a constant value, freezing any timestamp-seeded PRNG. Once the binary's cipher becomes deterministic, brute-force each output byte without understanding the VM or cipher internals.

## Concept

Override time() via LD_PRELOAD to return a constant value, freezing any timestamp-seeded PRNG. Once the binary's cipher becomes deterministic, brute-force each output byte without understanding the VM or cipher internals.

## Objective

Apply the documented LD PRELOAD time() Freeze for Deterministic Analysis (EKOPARTY 2017) technique when a challenge shows the same pattern.

## Prerequisites

- Install: pip install qiling

## Validation Notes

Extracted from a public technique handbook; not independently reproduced or executed in a challenge environment.

## Indicators

- See tools-advanced.md for full Triton reference. Quick usage:
- Triton (Dynamic Symbolic Execution)
- Brute-force input character-by-character against a binary using Intel Pin's inscount0 tool. Each correct character causes deeper execution (more instructions) in the comparison log
- Intel Pin Instruction-Counting Side Channel (Hackover CTF 2015)
- Override time() via LD_PRELOAD to return a constant value, freezing any timestamp-seeded PRNG. Once the binary's cipher becomes deterministic, brute-force each output byte without
- LD PRELOAD time() Freeze for Deterministic Analysis (EKOPARTY 2017)

## Tools

python

## Phases

### analysis: Recognize LD PRELOAD time() Freeze for Deterministic Analysis (EKOPARTY 2017)

Override time() via LD_PRELOAD to return a constant value, freezing any timestamp-seeded PRNG. Once the binary's cipher becomes deterministic, brute-force each output byte without understanding the VM or cipher internals.

### exploitation: LD PRELOAD time() Freeze for Deterministic Analysis (EKOPARTY 2017)

Apply the documented ld preload time() freeze for deterministic analysis (ekoparty 2017) technique with challenge-specific parameters and inspect the result.

```c
// freeze_time.c — compile: gcc -shared -fPIC -o freeze.so freeze_time.c
#include 

time_t time(time_t *t) {
    if (t) *t = 1234567890;
    return 1234567890;
}
```

### analysis: LD PRELOAD time() Freeze for Deterministic Analysis (EKOPARTY 2017) (implementation 2)

Apply the documented ld preload time() freeze for deterministic analysis (ekoparty 2017) technique with challenge-specific parameters and inspect the result.

```bash
# Build and use:
gcc -shared -fPIC -o freeze.so freeze_time.c
LD_PRELOAD=./freeze.so ./binary

# Byte-at-a-time oracle: run with frozen time, try each candidate byte,
# observe output — correct byte produces expected output character.
for byte in $(seq 0 255); do
    output=$(echo -n "$(printf '\x%02x' $byte)" | LD_PRELOAD=./freeze.so ./binary)
    # Check output against known/expected
done
```

### analysis: LD PRELOAD time() Freeze for Deterministic Analysis (EKOPARTY 2017) (implementation 3)

Apply the documented ld preload time() freeze for deterministic analysis (ekoparty 2017) technique with challenge-specific parameters and inspect the result.

```c
int rand(void) { return 42; }
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-reverse/tools-emulation.md`
- Commit: `b616f89fcc3ffe8a40fbb086429a3db2a3df0b32`
- URL: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-reverse/tools-emulation.md#triton-dynamic-symbolic-execution
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-reverse/tools-emulation.md
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-reverse/tools-emulation.md#intel-pin-instruction-counting-side-channel-hackover-ctf-2015
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-reverse/tools-emulation.md#ld-preload-time-freeze-for-deterministic-analysis-ekoparty-2017

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
