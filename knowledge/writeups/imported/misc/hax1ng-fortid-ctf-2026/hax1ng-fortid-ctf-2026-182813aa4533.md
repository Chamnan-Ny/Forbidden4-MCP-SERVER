# Rip & Tear

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-6982DCEBBA4C792D`
> Repository: hax1ng/fortid-ctf-2026
> Original path: misc/rip-and-tear/README.md
> Source: https://github.com/hax1ng/fortid-ctf-2026/blob/974ccc47ea3deba589d771499d692bb5cba86c5e/misc/rip-and-tear/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

The handout is a patch for Chocolate Doom (chocolate-doom.patch) and a gameplay.mkv recording of someone playing the patched build. The flag never appears on screen and is not written anywhere in the patch — it has to be recovered from how the game *behaves* in the video. The gameplay.mkv recording (~161 MB) is not committed here; it was provided by the challenge. The solver below expects it in the working directory.

## Concept

Reproduce the documented solution for Rip & Tear and recover the flag.

## Objective

Reproduce the documented solution for Rip & Tear and recover the flag.

## Prerequisites

- Install: python3 -m pip install numpy opencv-python

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- Initial analysis
- The core trick — Doom's screen "melt" leaks the RNG
- Running it

## Tools

python, git

## Phases

### analysis: Initial analysis

The patch adds one initialiser to src/doom/m_random.c: Two numbers jump out: the flag is exactly 32 bytes, and Doom's random table (rndtable) has exactly 256 entries. Since 32 × 8 = 256, every table entry stores exactly one flag bit, MSB first (entries 0–7 = F, 8–15 = o, …). The XOR only ever flips the lowest bit of a random value. So the question becomes: *how does the recording leak individual random values?*

```c
static const char* FLAG = "FortID{}";   // 32 bytes, asserted

for (i = 0; i > bitIndex) & 1;
    rndtable[i] ^= flagBit;          // XOR one flag bit into each table entry
}
```

### analysis: The core trick — Doom's screen "melt" leaks the RNG

Doom's between-screens transition (src/doom/f_wipe.c) is the famous melting effect, and it is driven straight off M_Random(): Each y[i] is a vertical strip's starting delay, visible as how far that column has fallen mid-wipe. The random value shows through its % 16 (first column) or % 3 (every other column), and flipping its lowest bit usually changes that remainder — which tells us whether the hidden flag bit was 0 or 1. Chocolate Doom packs two neighbouring pixels into one dpixel_t, so a 320-p

```c
y[0] = -(M_Random() % 16);                 // first column's start delay
for (i = 1; i  0)        y[i] = 0;
    else if (y[i] == -16) y[i] = -15;
}
```

**Expected:** shows through its % 16 (first column) or % 3 (every other column), and flipping its lowest bit usually changes that remainder — which tells us whether the hidden flag bit was 0 or 1.

### analysis: Running it

Perform the documented Running it step.

```bash
git clone https://github.com/chocolate-doom/chocolate-doom src_repo
python3 -m pip install numpy opencv-python
python3 solve.py          # expects gameplay.mkv and src_repo/ in the cwd
```

## Lessons Learned

- A 32-byte flag has exactly as many bits as Doom's 256-entry RNG table — the
- XOR with a single bit only perturbs a value's low bit, and % 16 / % 3 in
- You didn't have to beat Doom; you had to measure how Doom *melted*. Reconstruct
- Side channels love visual effects: anything derived from "random" and drawn to

## Source

- Repository: `hax1ng/fortid-ctf-2026`
- Path: `misc/rip-and-tear/README.md`
- Commit: `974ccc47ea3deba589d771499d692bb5cba86c5e`
- URL: https://github.com/hax1ng/fortid-ctf-2026/blob/974ccc47ea3deba589d771499d692bb5cba86c5e/misc/rip-and-tear/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
