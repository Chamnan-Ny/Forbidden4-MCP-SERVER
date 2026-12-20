# chronicles of future

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-F3FBE3EBA4940340`
> Repository: sajjadium/ctf-archives
> Original path: ctfs/ApoorvCTF/2025/hw/Chrono_Specter_The_Phantom_Execution/chronicles_of_future.md
> Source: https://github.com/sajjadium/ctf-archives/blob/39d1e8aae2d41a7424265874ec97f6c64f8f20f1/ctfs/ApoorvCTF/2025/hw/Chrono_Specter_The_Phantom_Execution/chronicles_of_future.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Ctfs
**Difficulty:** 

## Description

The CPU operates in a peculiar manner: It follows a strict instruction set, allowing data to be loaded, stored, printed, and flushed Output But this flaw, this _temporal drift_, hints at something more. If one were to carefully manipulate the execution flow, to trick the Chrono Engine into glimpsing forbidden memory before it realizes its mistake… perhaps the past could be rewritten.

## Concept

The CPU operates in a peculiar manner: It follows a strict instruction set, allowing data to be loaded, stored, printed, and flushed Output But this flaw, this _temporal drift_, hints at something more. If one were to carefully manipulate the execution flow, to trick the Chrono Engine into glimpsing forbidden memory before it realizes its mistake… perhaps the past could be rewritten.

## Objective

Reproduce the documented solution for chronicles of future and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- "Chrono Specter: The Phantom Execution"
- "Chrono Specter: The Phantom Execution"** (command 2)

## Tools

radare2

## Phases

### analysis: **"Chrono Specter: The Phantom Execution"**

The CPU operates in a peculiar manner: It follows a strict instruction set, allowing data to be loaded, stored, printed, and flushed Output But this flaw, this _temporal drift_, hints at something more. If one were to carefully manipulate the execution flow, to trick the Chrono Engine into glimpsing forbidden memory before it realizes its mistake… perhaps the past could be rewritten.

Documented artifact:
# Load value from memory into a register
load $rX address       # rX ← MEM[address]
load $rX offset($rY)   # rX ← MEM[rY + offset]

# Store register value into memory
set $rX address        # MEM[address] ← rX

# Print register value
print $rX             # Output value of rX

# Flush memory address from cache
flush address         # Removes address from cache

**Expected:** output of first batch

output of second batch
...
error code 1//out of bound exception
error code 2//unknown register
error code 3//unknown command

### analysis: **"Chrono Specter: The Phantom Execution"** (command 2)

The CPU operates in a peculiar manner: It follows a strict instruction set, allowing data to be loaded, stored, printed, and flushed Output But this flaw, this _temporal drift_, hints at something more. If one were to carefully manipulate the execution flow, to trick the Chrono Engine into glimpsing forbidden memory before it realizes its mistake… perhaps the past could be rewritten.

Documented artifact:
batch:
load $r1 10
print $r1

batch:
load $r2 4($r1)
set $r2 20
print $r2

**Expected:** output of first batch

output of second batch
...
error code 1//out of bound exception
error code 2//unknown register
error code 3//unknown command

## Source

- Repository: `sajjadium/ctf-archives`
- Path: `ctfs/ApoorvCTF/2025/hw/Chrono_Specter_The_Phantom_Execution/chronicles_of_future.md`
- Commit: `39d1e8aae2d41a7424265874ec97f6c64f8f20f1`
- URL: https://github.com/sajjadium/ctf-archives/blob/39d1e8aae2d41a7424265874ec97f6c64f8f20f1/ctfs/ApoorvCTF/2025/hw/Chrono_Specter_The_Phantom_Execution/chronicles_of_future.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
