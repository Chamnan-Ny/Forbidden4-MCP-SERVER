# Stack Building

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-4606B93C63A49660`
> Repository: sajjadium/ctf-archives
> Original path: ctfs/Ctrl+Space/2025/Quals/misc/stack_building/README.md
> Source: https://github.com/sajjadium/ctf-archives/blob/39d1e8aae2d41a7424265874ec97f6c64f8f20f1/ctfs/Ctrl+Space/2025/Quals/misc/stack_building/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Ctfs
**Difficulty:** 

## Description

radio drw0if, marcog Welcome to our virtual satellite! The following endpoints allows you to retrieve the 3 parts of the full flag: Link layer at :10015 Channel coding at :10016 Modulated signal at :10017 Please read the attached file carefully to get how the communication stack is built and how to use the taps provided at different parts of the stack.

## Concept

radio drw0if, marcog Welcome to our virtual satellite! The following endpoints allows you to retrieve the 3 parts of the full flag: Link layer at :10015 Channel coding at :10016 Modulated signal at :10017 Please read the attached file carefully to get how the communication stack is built and how to use the taps provided at different parts of the stack.

## Objective

Reproduce the documented solution for Stack Building and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Link layer
- Channel coding

## Tools

file

## Phases

### analysis: Link layer

Using the service at port 10015 it is possible to directly access the data link layer and exchange TC and TM frames directly:

Documented artifact:
______________       _____________       _______________     
                    |              |     |             |     |               |    
    taps:10015 ---> | Frame parser | --> | Application | --> | Frame builder | ---> taps:10015
                    |______________|     |_____________|     |_______________|

### analysis: Channel coding

Using the service at port 10016 it is possible to directly access the channel before the modulation takes place, you get a plain bitstream:

Documented artifact:
______       _____________      _____       ______________       _____________
                   |      |     |             |    |     |     |              |     |             |
    taps:10016 --->| Sync | --> | Descrambler | -> | FEC | --> | Frame parser | --> | Application |
                   |______|     |_____________|    |_____|     |______________|     |_____________|

     _____________       _______________       _____      ___________       ______     
    |             |     |               |     |     |    |           |     |      |    
    | Application | --> | Frame builder | --> | FEC | -> | Scrambler | --> | Sync | --> taps:10016
    |_____________|     |_______________|     |_____|    |___________|     |______|

## Source

- Repository: `sajjadium/ctf-archives`
- Path: `ctfs/Ctrl+Space/2025/Quals/misc/stack_building/README.md`
- Commit: `39d1e8aae2d41a7424265874ec97f6c64f8f20f1`
- URL: https://github.com/sajjadium/ctf-archives/blob/39d1e8aae2d41a7424265874ec97f6c64f8f20f1/ctfs/Ctrl+Space/2025/Quals/misc/stack_building/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
