# text lemniscate

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-C1F1D67A6224A994`
> Repository: acisoru/ctfcup2026-quals
> Original path: reverse/21st-century-man/src/generator/lemniscate/README.md
> Source: https://github.com/acisoru/ctfcup2026-quals/blob/a2b908b6fc9bcf44bf3aa8bad19b1932a167929c/reverse/21st-century-man/src/generator/lemniscate/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** Ctfcup 2026 Quals
**Difficulty:** 

## Description

The font (DejaVu Sans Bold, see assets/LICENSE_DEJAVU) is built in; --font file.ttf uses another.

## Concept

The font (DejaVu Sans Bold, see assets/LICENSE_DEJAVU) is built in; --font file.ttf uses another.

## Objective

Reproduce the documented solution for text lemniscate and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Build
- Use

## Tools

file

## Phases

### analysis: Build

The font (DejaVu Sans Bold, see assets/LICENSE_DEJAVU) is built in; --font file.ttf uses another.

```bash
cargo build --release          # binary: target/release/text_lemniscate
cargo test --release           # checks the requirement end to end on "Hi"
```

### analysis: Use

eval prints CSV: x,y,in_text,in_region,h_re,h_im,abs_h,log_abs_h,phi_re,phi_im (φ only for points of S). Far from the text |h| can overflow to inf; log_abs_h stays exact. Every build prints a region check: whether the smoothed text fits inside the region (|h| > 1 on its whole edge), how many poles lie inside it, and how many sample points of the region outside the traced outline land in |z| < 1 (always 0).

```bash
# smooth "Hello", h on an automatic box (margin 0.15), disk map, save everything
text_lemniscate build "Hello" -d 1500 -o hello.svg --model hello.json \
    --polygon hello_polygon.csv --outline hello_outline.csv

# a circle instead of a box, or explicit bounds
text_lemniscate build "Map" --region circle --margin 0.1
text_lemniscate build "Hi" --bounds=-0.3,-0.4,1.6,1.1          # x0,y0,x1,y1  (cx,cy,r for a circle)

# evaluate h and φ from the saved model; map disk points back into the text
text_lemniscate eval --model hello.json --at 0.3,0.4 --at 3,0.85 --points pts.csv
text_lemniscate eval --model hello.json --inverse 0,0 --inverse 0.5,0.2
```

## Source

- Repository: `acisoru/ctfcup2026-quals`
- Path: `reverse/21st-century-man/src/generator/lemniscate/README.md`
- Commit: `a2b908b6fc9bcf44bf3aa8bad19b1932a167929c`
- URL: https://github.com/acisoru/ctfcup2026-quals/blob/a2b908b6fc9bcf44bf3aa8bad19b1932a167929c/reverse/21st-century-man/src/generator/lemniscate/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
