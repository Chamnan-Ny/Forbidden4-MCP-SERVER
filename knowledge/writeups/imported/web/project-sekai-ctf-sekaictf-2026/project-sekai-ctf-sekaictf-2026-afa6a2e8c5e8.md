# 6‑7 Puzzle Hunt — Write‑up

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-4AD39BBD52C59700`
> Repository: project-sekai-ctf/sekaictf-2026
> Original path: game/67-hunt/solution/67solve.md
> Source: https://github.com/project-sekai-ctf/sekaictf-2026/blob/e35651f972e1c4f355c18427b3063a9ac98fb2cd/game/67-hunt/solution/67solve.md
> License: GPL
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** Sekaictf 2026
**Difficulty:** 

## Description

Shade cells so the shaded squares form one connected group with no 2×2 block. Each clue lists the lengths of the runs of shaded cells among its 8 neighbours — here always a single 6 or 7, i.e. one block of that many shaded neighbours.* A clue of 7 means 7 of its 8 neighbours are shaded in a single run (only one neighbour empty); a 6 means 6 in a run. That's extremely restrictive and gets you moving fast. Puzzle: Solution (# = shaded, digits = clues, · = empty): Reward:

## Concept

Shade cells so the shaded squares form one connected group with no 2×2 block. Each clue lists the lengths of the runs of shaded cells among its 8 neighbours — here always a single 6 or 7, i.e. one block of that many shaded neighbours.* A clue of 7 means 7 of its 8 neighbours are shaded in a single run (only one neighbour empty); a 6 means 6 in a run. That's extremely restrictive and gets you moving fast. Puzzle: Solution (# = shaded, digits = clues, · = empty): Reward:

## Objective

Reproduce the documented solution for 6‑7 Puzzle Hunt — Write‑up and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 1. Tapa
- 1. Tapa (command 2)
- 1. Tapa (command 3)
- 2. Nurikabe

## Phases

### analysis: 1. Tapa

Shade cells so the shaded squares form one connected group with no 2×2 block. Each clue lists the lengths of the runs of shaded cells among its 8 neighbours — here always a single 6 or 7, i.e. one block of that many shaded neighbours.* A clue of 7 means 7 of its 8 neighbours are shaded in a single run (only one neighbour empty); a 6 means 6 in a run. That's extremely restrictive and gets you moving fast. Puzzle: Solution (# = shaded, digits = clues, · = empty): Reward:

Documented artifact:
· · · · · · · · · ·
· 6 · · 6 · 7 · 7 ·
· · · · · · · · 7 ·
· · · 6 · · · · · ·
· 6 · · · · 6 · · ·
· · · 7 · · · · 6 ·
· · · · · · · · · ·
· 7 · · · · 7 · · ·
· 7 · 7 · · · · 7 ·
· · · · · · · · · ·

### analysis: 1. Tapa (command 2)

Shade cells so the shaded squares form one connected group with no 2×2 block. Each clue lists the lengths of the runs of shaded cells among its 8 neighbours — here always a single 6 or 7, i.e. one block of that many shaded neighbours.* A clue of 7 means 7 of its 8 neighbours are shaded in a single run (only one neighbour empty); a 6 means 6 in a run. That's extremely restrictive and gets you moving fast. Puzzle: Solution (# = shaded, digits = clues, · = empty): Reward:

Documented artifact:
# # # · # # # # # #
# 6 # · 6 # 7 # 7 #
· · # # # # · # 7 #
# # # 6 · # # # # #
# 6 # # · # 6 # · ·
· · # 7 # · · # 6 #
# # # # # # # # # #
# 7 # · # · 7 # · #
# 7 # 7 # # # # 7 #
# # # # # · · # # #

### analysis: 1. Tapa (command 3)

Shade cells so the shaded squares form one connected group with no 2×2 block. Each clue lists the lengths of the runs of shaded cells among its 8 neighbours — here always a single 6 or 7, i.e. one block of that many shaded neighbours.* A clue of 7 means 7 of its 8 neighbours are shaded in a single run (only one neighbour empty); a 6 means 6 in a run. That's extremely restrictive and gets you moving fast. Puzzle: Solution (# = shaded, digits = clues, · = empty): Reward:

Documented artifact:
You discover a J-shaped 7-omino.

┏━━━━━━━━━━━━━━━┓
┃ S   E   K   A ┃
┗━━━━━━━┓   ┏━━━┛
        ┃ I ┃
    ┏━━━┛   ┃
    ┃ 6   7 ┃
    ┗━━━━━━━┛

### analysis: 2. Nurikabe

Each number is an "island" of exactly that many white cells. Islands never touch orthogonally. Everything else is "sea" (black): all connected, with no 2×2 block of sea.* With only 6s and 7s, the islands are fairly large but the no‑2×2 and full‑connectivity rules on the sea pin everything down. Puzzle: Solution (# = sea, digits = clues, · = island): Reward:

Documented artifact:
· · · · · · · · · ·
· · · · · · · · · ·
· · · · · · · · · ·
6 · · · · · · · · ·
· · · · 7 · · · · ·
· · · · · · · · · ·
· · · 7 · · · · · 6
· 6 · · · · 6 · · ·
· · · · · 7 · · · ·
· · · · · · · · · ·

### analysis: 2. Nurikabe (command 2)

Each number is an "island" of exactly that many white cells. Islands never touch orthogonally. Everything else is "sea" (black): all connected, with no 2×2 block of sea.* With only 6s and 7s, the islands are fairly large but the no‑2×2 and full‑connectivity rules on the sea pin everything down. Puzzle: Solution (# = sea, digits = clues, · = island): Reward:

Documented artifact:
# # # # # # # # # #
· · · · # · · · # ·
· # # # # · # # # ·
6 # · · # · # · # ·
# # · # 7 · # · # ·
· # · # # # # · # ·
· # · 7 · # · · # 6
· 6 # # # # 6 # # #
# · · # · 7 # # · #
# # # # # · · · · #

### analysis: 2. Nurikabe (command 3)

Each number is an "island" of exactly that many white cells. Islands never touch orthogonally. Everything else is "sea" (black): all connected, with no 2×2 block of sea.* With only 6s and 7s, the islands are fairly large but the no‑2×2 and full‑connectivity rules on the sea pin everything down. Puzzle: Solution (# = sea, digits = clues, · = island): Reward:

Documented artifact:
You discover an I-shaped 7-omino.

┏━━━━━━━┓
┃ {   S ┃
┗━━━┓   ┃
    ┃ E ┃
    ┃   ┃
    ┃ K ┃
    ┃   ┃
    ┃ A ┃
    ┃   ┃
    ┃ I ┃
    ┃   ┃
    ┃ } ┃
    ┗━━━┛

### analysis: 3. Fillomino

Fill every cell with a number so that each connected region of equal numbers has a size equal to that number, and no two regions of the same size touch.* It's tempting to assume everything is a 6 or a 7, but the sizes can't all reconcile that way — a handful of small "filler" regions (a couple of 2s, a lone 1) are needed to make it consistent. That's the trick of this one. Puzzle: Solution (each cell = its region's size): Reward:

Documented artifact:
· · · · · · 6 · · 7
6 · 7 6 · 7 6 · · ·
7 · · · 6 · · · · ·
6 · · · · · · · · ·
7 7 · · · · · · · ·
7 7 · 7 · · · 6 · ·
· · · 6 · 6 6 7 · ·
7 6 · 7 6 6 · · 7 7
6 · 7 · · 7 · 7 · ·
6 · 6 · · · 7 · 7 ·

### analysis: 3. Fillomino (command 2)

Fill every cell with a number so that each connected region of equal numbers has a size equal to that number, and no two regions of the same size touch.* It's tempting to assume everything is a 6 or a 7, but the sizes can't all reconcile that way — a handful of small "filler" regions (a couple of 2s, a lone 1) are needed to make it consistent. That's the trick of this one. Puzzle: Solution (each cell = its region's size): Reward:

Documented artifact:
6 6 6 6 7 7 6 6 7 7
6 7 7 6 7 7 6 6 6 7
7 7 7 7 6 7 7 7 6 7
6 6 6 7 6 6 6 6 7 7
7 7 6 6 7 6 7 7 6 7
7 7 6 7 7 7 7 6 6 6
7 7 2 6 6 6 6 7 6 6
7 6 2 7 6 6 2 7 7 7
6 6 7 7 7 7 2 7 7 2
6 6 6 2 2 7 7 1 7 2

### analysis: 3. Fillomino (command 3)

Fill every cell with a number so that each connected region of equal numbers has a size equal to that number, and no two regions of the same size touch.* It's tempting to assume everything is a 6 or a 7, but the sizes can't all reconcile that way — a handful of small "filler" regions (a couple of 2s, a lone 1) are needed to make it consistent. That's the trick of this one. Puzzle: Solution (each cell = its region's size): Reward:

Documented artifact:
You discover a G-shaped 7-omino.

┏━━━━━━━┓
┃ C   R ┃
┃   ┏━━━┛
┃ _ ┃
┃   ┣━━━┓
┃ E ┃ _ ┃
┃   ╹   ┃
┃ _   S ┃
┗━━━━━━━┛

### analysis: 4. Shikaku

Divide the whole grid into rectangles so that each rectangle contains exactly one number, equal to its area.* The clues are 6s and 7s, and they sum to 100 — exactly the area of the 10×10 grid, so the rectangles tile it perfectly. Puzzle: Solution (letters A–P label the 16 rectangles): Reward:

Documented artifact:
· 6 · · · · 7 · · ·
· · · · · · · · · 6
· · · · 6 · · · · ·
· · · · · · · · · ·
· · · · 7 · · · · ·
· 6 6 · · 7 · · · ·
· · · 7 · · · · · 6
· 6 · · · 6 · 6 6 ·
· · · · · · · · · ·
· 6 · · · · · · · 6

### analysis: 4. Shikaku (command 2)

Divide the whole grid into rectangles so that each rectangle contains exactly one number, equal to its area.* The clues are 6s and 7s, and they sum to 100 — exactly the area of the 10×10 grid, so the rectangles tile it perfectly. Puzzle: Solution (letters A–P label the 16 rectangles): Reward:

Documented artifact:
A A G D D H B C C C
A A G D D H B C C C
A A G D D H B M N J
F F G I E H B M N J
F F G I E H B M N J
F F G I E H B M N J
K K K I E H B M N J
K K K I E L L M N J
O O O I E L L P P P
O O O I E L L P P P

### analysis: 4. Shikaku (command 3)

Divide the whole grid into rectangles so that each rectangle contains exactly one number, equal to its area.* The clues are 6s and 7s, and they sum to 100 — exactly the area of the 10×10 grid, so the rectangles tile it perfectly. Puzzle: Solution (letters A–P label the 16 rectangles): Reward:

Documented artifact:
You discover an S-shaped 7-omino.

        ┏━━━━━━━━━━━┓
        ┃ I   T   S ┃
        ┃   ┏━━━━━━━┛
        ┃ E ┃
┏━━━━━━━┛   ┃
┃ N   T   E ┃
┗━━━━━━━━━━━┛

## Source

- Repository: `project-sekai-ctf/sekaictf-2026`
- Path: `game/67-hunt/solution/67solve.md`
- Commit: `e35651f972e1c4f355c18427b3063a9ac98fb2cd`
- URL: https://github.com/project-sekai-ctf/sekaictf-2026/blob/e35651f972e1c4f355c18427b3063a9ac98fb2cd/game/67-hunt/solution/67solve.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
