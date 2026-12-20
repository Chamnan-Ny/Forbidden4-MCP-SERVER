# Not Just a Hobby - LA CTF 2025 Writeup

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-AB57FEF2332C1FB8`
> Repository: hax1ng/LACTF2026
> Original path: misc/not_just_a_hobby/README.md
> Source: https://github.com/hax1ng/LACTF2026/blob/53a87adf323c6e03326965f13b4286ea2867df82/misc/not_just_a_hobby/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** LACTF 2026
**Difficulty:** 

## Description

We're given a single file called v.v - a roughly 5000 line file with a .v extension. That's it. No description, no hints, just "It's not just a hobby!!!"

## Concept

We're given a single file called v.v - a roughly 5000 line file with a .v extension. That's it. No description, no hints, just "It's not just a hobby!!!"

## Objective

Reproduce the documented solution for Not Just a Hobby - LA CTF 2025 Writeup and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- What Even Is This File?
- The Twist: What's With the `7'd` Prefix?

## Tools

python, file

## Phases

### analysis: What Even Is This File?

Opening v.v, we see something like this: This is Verilog - a hardware description language used for programming FPGAs and designing digital circuits. The file defines a VGA display module that takes x,y coordinates and outputs RGB color values. The code is basically saying: "If the pixel is at any of these specific coordinates, make it black." There are about 15,000 coordinate pairs listed. This is clearly encoding an image!

Documented artifact:
module v (
    input [6:0] x,
    input [6:0] y,
    output reg [3:0] vga_r,
    output reg [3:0] vga_g,
    output reg [3:0] vga_b
);

    always @(*) begin
        if ((x == 7'd588 && y == 43) || (x == 482 && y == 7'd513) || (x == 7'd279 && y == 617) ||
        (x == 210 && y == 424) || (x == 7'd161 && y == 7'd596) || ...

**Expected:** we see something like this: This is Verilog - a hardware description language used for programming FPGAs and designing digital circuits.

### analysis: The Twist: What's With the `7'd` Prefix?

Looking at the coordinates, some have a 7'd prefix and some don't: In Verilog, 7'd588 means "588 as a 7-bit decimal value." But here's the thing - a 7-bit value can only hold numbers from 0 to 127! So 7'd588 would overflow. Looking at the input declaration: input [6:0] x - that's a 7-bit input. The coordinates go up to 640, but the actual signal can only hold values 0-127. The key insight: We need to apply modulo 128 to get the actual pixel positions. But which coordinates do we use? After some

Documented artifact:
(x == 7'd588 && y == 43)      // x has prefix, y doesn't
(x == 482 && y == 7'd513)     // x doesn't, y has prefix
(x == 7'd279 && y == 7'd617)  // both have prefix
(x == 210 && y == 424)        // neither has prefix

## Lessons Learned

- .v files are Verilog - a hardware description language 2.
- The 7'd prefix means "7-bit decimal" which overflows for large values 3.
- The presence/absence of the prefix was used to encode which pixels matter 4.
- Always think about what constraints hardware puts on values (7-bit = 0-127)

## Source

- Repository: `hax1ng/LACTF2026`
- Path: `misc/not_just_a_hobby/README.md`
- Commit: `53a87adf323c6e03326965f13b4286ea2867df82`
- URL: https://github.com/hax1ng/LACTF2026/blob/53a87adf323c6e03326965f13b4286ea2867df82/misc/not_just_a_hobby/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
