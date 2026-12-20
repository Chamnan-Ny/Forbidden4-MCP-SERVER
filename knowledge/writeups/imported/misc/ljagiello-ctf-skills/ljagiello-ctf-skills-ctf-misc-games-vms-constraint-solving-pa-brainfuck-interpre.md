# CTF Misc - Games, VMs & Constraint Solving (Part 2) - Brainfuck Interpreter Instrumentation (BearCatCTF 2026)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-0AB3D6D2B920A3E4`
> Repository: ljagiello/ctf-skills
> Original path: ctf-misc/games-and-vms-2.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-misc/games-and-vms-2.md#brainfuck-interpreter-instrumentation-bearcatctf-2026
> License: MIT
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `scripting`
**Platform:** CTF Skills
**Difficulty:** 

## Description

(Ghost Ship): Large Brainfuck program (10K+ instructions) validates a flag character-by-character. Full reverse engineering is impractical.

## Concept

Apply the documented Brainfuck Interpreter Instrumentation (BearCatCTF 2026) technique when a challenge shows the same pattern.

## Objective

Apply the documented Brainfuck Interpreter Instrumentation (BearCatCTF 2026) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- (Ghost Ship): Large Brainfuck program (10K+ instructions) validates a flag character-by-character. Full reverse engineering is impractical.
- Brainfuck Interpreter Instrumentation (BearCatCTF 2026)

## Tools

python

## Phases

### analysis: Recognize Brainfuck Interpreter Instrumentation (BearCatCTF 2026)

(Ghost Ship): Large Brainfuck program (10K+ instructions) validates a flag character-by-character. Full reverse engineering is impractical.

### exploitation: Brainfuck Interpreter Instrumentation (BearCatCTF 2026)

Apply the documented brainfuck interpreter instrumentation (bearcatctf 2026) technique with challenge-specific parameters and inspect the result.

```python
def run_bf_instrumented(code, input_bytes, max_steps=500000):
    tape = [0] * 30000
    dp, ip, inp_idx = 0, 0, 0
    for _ in range(max_steps):
        if ip >= len(code): break
        c = code[ip]
        if c == '+': tape[dp] = (tape[dp] + 1) % 256
        elif c == '-': tape[dp] = (tape[dp] - 1) % 256
        elif c == '>': dp += 1
        elif c == '<': dp -= 1
        elif c == '.': pass  # output
        elif c == ',':
            tape[dp] = input_bytes[inp_idx] if inp_idx < len(input_bytes) else 0
            inp_idx += 1
        elif c == '[' and tape[dp] == 0:
            # skip to matching ]
            ...
        elif c == ']' and tape[dp] != 0:
            # jump back to matching [
            ...
        ip += 1
    return tape

# Brute-force: ~40 positions × 95 chars = 3800 runs
flag = []
for pos in range(40):
    for c in range(32, 127):
        candidate = flag + [c] + [ord('A')] * (39 - pos)
        tape = run_bf_instrumented(code, candidate)
        if tape[WRONG_COUNT_CELL] == 0:  # No errors up to this position
            flag.append(c)
            break
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-misc/games-and-vms-2.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-misc/games-and-vms-2.md#brainfuck-interpreter-instrumentation-bearcatctf-2026

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
