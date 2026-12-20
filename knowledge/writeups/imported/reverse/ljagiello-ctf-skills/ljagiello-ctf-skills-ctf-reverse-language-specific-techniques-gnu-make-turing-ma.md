# CTF Reverse - Language-Specific Techniques - GNU Make Turing Machine Simulator (Hack.lu 2018)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-FB9CB70D310AB9B8`
> Repository: ljagiello/ctf-skills
> Original path: ctf-reverse/languages.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-reverse/languages.md#gnu-make-turing-machine-simulator-hacklu-2018
> License: MIT
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** CTF Skills
**Difficulty:** 

## Description

A Makefile implements a Turing machine using only Make macros. The tape is a unary number encoded as +++- (each + is a 1, each - is a 0), the state transition table is 14 whitespace-separated words (9 bits each), and recursive $(eval) calls drive the state machine until it halts. Reverse-engineer the program by decoding the transition table and matching it against catalogued busy-beaver machines on the bbchallenge.org database, or by re-implementing the interpreter in Python.

## Concept

Apply the documented GNU Make Turing Machine Simulator (Hack.lu 2018) technique when a challenge shows the same pattern.

## Objective

Apply the documented GNU Make Turing Machine Simulator (Hack.lu 2018) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- A Makefile implements a Turing machine using only Make macros. The tape is a unary number encoded as +++- (each + is a 1, each - is a 0), the state transition table is 14 whitespac
- GNU Make Turing Machine Simulator (Hack.lu 2018)

## Tools

python

## Phases

### analysis: Recognize GNU Make Turing Machine Simulator (Hack.lu 2018)

A Makefile implements a Turing machine using only Make macros. The tape is a unary number encoded as +++- (each + is a 1, each - is a 0), the state transition table is 14 whitespace-separated words (9 bits each), and recursive $(eval) calls drive the state machine until it halts. Reverse-engineer the program by decoding the transition table and matching it against catalogued busy-beaver machines on the bbchallenge.org database, or by re-implementing the interpreter in Python.

### exploitation: GNU Make Turing Machine Simulator (Hack.lu 2018)

Apply the documented gnu make turing machine simulator (hack.lu 2018) technique with challenge-specific parameters and inspect the result.

Documented artifact:
# Example sink — 14 words of 9 bits each form the transition table
PROGRAM := 0 1A 1R 1 1B 1L 1 1C 1R 0 1D 1L 0 1A 1L 1 1E 1R 1 1A 1L \
           1 1A 1L 0 1E 1R 0 1F 1R 0 1F 1L 1 1E 1L 1 1H 1R 0 1C 1R

### analysis: GNU Make Turing Machine Simulator (Hack.lu 2018) (implementation 2)

Apply the documented gnu make turing machine simulator (hack.lu 2018) technique with challenge-specific parameters and inspect the result.

```python
# Python decoder for the table
def decode_transition(word):
    bits = int(word, 2)
    write = bits >> 7 & 1
    move  = "LR"[bits >> 6 & 1]
    state = chr(ord("A") + (bits & 0x3F))
    return write, move, state

# Simulate until HALT
tape = [0] * 4096
head = 2048
state = "A"
while state != "H":
    symbol = tape[head]
    idx = (ord(state) - ord("A")) * 2 + symbol
    write, move, state = decode_transition(PROGRAM[idx])
    tape[head] = write
    head += 1 if move == "R" else -1
print(sum(tape))   # Busy-beaver score → hashed for the flag
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-reverse/languages.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-reverse/languages.md#gnu-make-turing-machine-simulator-hacklu-2018

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
