# CTF Misc - Games, VMs & Constraint Solving (Part 2) - WASM Linear Memory Manipulation (BearCatCTF 2026)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-3578AD3DFF85B0E7`
> Repository: ljagiello/ctf-skills
> Original path: ctf-misc/games-and-vms-2.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-misc/games-and-vms-2.md#wasm-linear-memory-manipulation-bearcatctf-2026
> License: MIT
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** CTF Skills
**Difficulty:** 

## Description

(Dubious Doubloon): Browser game compiled to WebAssembly with win conditions requiring luck (e.g., 15 consecutive coin flips). WASM linear memory is flat and unprotected.

## Concept

Apply the documented WASM Linear Memory Manipulation (BearCatCTF 2026) technique when a challenge shows the same pattern.

## Objective

Apply the documented WASM Linear Memory Manipulation (BearCatCTF 2026) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed.

## Indicators

- (Dubious Doubloon): Browser game compiled to WebAssembly with win conditions requiring luck (e.g., 15 consecutive coin flips). WASM linear memory is flat and unprotected.
- WASM Linear Memory Manipulation (BearCatCTF 2026)

## Tools

objdump, file

## Phases

### analysis: Recognize WASM Linear Memory Manipulation (BearCatCTF 2026)

(Dubious Doubloon): Browser game compiled to WebAssembly with win conditions requiring luck (e.g., 15 consecutive coin flips). WASM linear memory is flat and unprotected.

### exploitation: WASM Linear Memory Manipulation (BearCatCTF 2026)

Apply the documented wasm linear memory manipulation (bearcatctf 2026) technique with challenge-specific parameters and inspect the result.

```javascript
const { readFileSync } = require('fs');
const wasmBuffer = readFileSync('game.wasm');
const { instance } = await WebAssembly.instantiate(wasmBuffer, imports);
const mem = new DataView(instance.exports.memory.buffer);

// Patch game variables at known offsets
mem.setInt32(0x102918, 14, true);   // streak counter = 14 (need 15)
mem.setInt32(0x102898, 100, true);  // win chance = 100%

// One more flip → guaranteed win → flag decoded
const result = instance.exports.flipCoin();
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-misc/games-and-vms-2.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-misc/games-and-vms-2.md#wasm-linear-memory-manipulation-bearcatctf-2026

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
