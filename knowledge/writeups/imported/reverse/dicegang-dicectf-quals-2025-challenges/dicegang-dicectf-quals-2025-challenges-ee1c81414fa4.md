# debugalyzer

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-791B0BF477208285`
> Repository: dicegang/dicectf-quals-2025-challenges
> Original path: rev/debugalyzer/README.md
> Source: https://github.com/dicegang/dicectf-quals-2025-challenges/blob/0dc2f550a9c7666f11c4fa85efb313292dd518df/rev/debugalyzer/README.md
> License: GPL
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** Dicectf Quals 2025 Challenges
**Difficulty:** 

## Description

We're given a binary dwarf and small binary main which prints 'Debug me!'. dwarf is a modified DWARF4 data parser with some added opcodes. check_flag takes 2 uleb128 offsets, followed by an 'op' byte an an 'expected' byte. If flag[off1] flag[off2] != expected, then flag_ok is set to false.

## Concept

We're given a binary dwarf and small binary main which prints 'Debug me!'. dwarf is a modified DWARF4 data parser with some added opcodes. check_flag takes 2 uleb128 offsets, followed by an 'op' byte an an 'expected' byte. If flag[off1] flag[off2] != expected, then flag_ok is set to false.

## Objective

Reproduce the documented solution for debugalyzer and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Analysis
- Analysis (command 2)

## Tools

z3

## Phases

### analysis: Analysis

We're given a binary dwarf and small binary main which prints 'Debug me!'. dwarf is a modified DWARF4 data parser with some added opcodes. check_flag takes 2 uleb128 offsets, followed by an 'op' byte an an 'expected' byte. If flag[off1] flag[off2] != expected, then flag_ok is set to false.

```c
case 0x51:
            { // DW_LNE_set_flag
                int off = read_uleb128(&data, &size);
                if (size == 0)
                    break;
                uint8_t val = *data;
                data++;
                size--;
                flag[off] = val;
                break;
            }
```

### analysis: Analysis (command 2)

We're given a binary dwarf and small binary main which prints 'Debug me!'. dwarf is a modified DWARF4 data parser with some added opcodes. check_flag takes 2 uleb128 offsets, followed by an 'op' byte an an 'expected' byte. If flag[off1] flag[off2] != expected, then flag_ok is set to false.

```c
case 0x52:
            { // DW_LNE_check_flag
                int off1 = read_uleb128(&data, &size);
                if (size == 0)
                    break;
                uint8_t f1 = flag[off1];

                int off2 = read_uleb128(&data, &size);
                if (size == 0)
                    break;
                uint8_t f2 = flag[off2];

                uint8_t op = *data;
                data++;
                size--;
                if (size == 0)
                    break;

                uint8_t res;
                switch (op)
                {
                case OP_ADD:
                    res = f1 + f2;
                    break;
                case OP_SUB:
                    res = f1 - f2;
                    break;
                case OP_MUL:
                    res = f1 * f2;
                    break;
                case OP_XOR:
                    res = f1 ^ f2;
                    break;
                default:
                    res = 0;
                    break;
                }

                uint8_t expected = *data;
                data++;
                size--;
                if (size == 0)
                    break;
                if (res != expected)
                {
                    flag_ok = 0;
                }

                break;
            }
```

## Source

- Repository: `dicegang/dicectf-quals-2025-challenges`
- Path: `rev/debugalyzer/README.md`
- Commit: `0dc2f550a9c7666f11c4fa85efb313292dd518df`
- URL: https://github.com/dicegang/dicectf-quals-2025-challenges/blob/0dc2f550a9c7666f11c4fa85efb313292dd518df/rev/debugalyzer/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
