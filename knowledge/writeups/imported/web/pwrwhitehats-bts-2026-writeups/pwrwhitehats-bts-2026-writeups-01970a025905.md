# FAQ — W

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-B3CAF212C86CB544`
> Repository: PWrWhiteHats/BtS-2026-Writeups
> Original path: web/w/challenge/public/faq.html
> Source: https://github.com/PWrWhiteHats/BtS-2026-Writeups/blob/64019cc2850bad31610780ce87689b74d3dc3977/web/w/challenge/public/faq.html
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

The most revolutionary image sharing platform in the world. Instead of posting PNGs, you upload a WASM painter that draws them for you. Less space used, less S3 costs.

## Concept

The most revolutionary image sharing platform in the world. Instead of posting PNGs, you upload a WASM painter that draws them for you. Less space used, less S3 costs.

## Objective

Reproduce the documented solution for FAQ — W and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Example: solid color fill (WAT)
- Example: horizontal gradient (WAT)

## Phases

### analysis: Example: solid color fill (WAT)

This minimal example fills every pixel with the color passed in (r, g, b). Save it as fill.wat and compile with wat2wasm fill.wat -o fill.wasm (WABT toolkit).

**Expected:** (module
  (memory (export "memory") 5)

  (func (export "fill")
    (param $ptr i32) (param $w i32) (param $h i32)
    (param $r i32) (param $g i32) (param $b i32)

    (local $i   i32)
    (local $len i32)
    (local $pixel i32)

    ;; pixel = r | (g << 8) | (b << 16) | (0xFF << 24)
    (local.set $pixel
      (i32.or
        (i32.or (local.get $r)
                (i32.shl (local.get $g) (i32.const 8)))
        (i32.or (i32.shl (local.get $b) (i32.const 16))
                (i32.shl (i32.const 255) (i32.const 24)))))

    ;; len = w * h
    (local.set $len (i32.mul (local.get $w) (local.get $h)))

    ;; for (i = 0; i < len; i++)
    (block $break (loop $loop
      (br_if $break (i32.ge_u (local.get $i) (local.get $len)))

      ;; store pixel at ptr + i * 4
      (i32.store
        (i32.add (local.get $ptr)
                 (i32.shl (local.get $i) (i32.const 2)))
        (local.get $pixel))

      (local.set $i (i32.add (local.get $i) (i32.const 1)))
      (br $loop)
    ))
  )
)

### analysis: Example: horizontal gradient (WAT)

A more interesting painter that fades the color from full brightness on the left to black on the right.

**Expected:** (module
  (memory (export "memory") 5)

  (func (export "fill")
    (param $ptr i32) (param $w i32) (param $h i32)
    (param $r i32) (param $g i32) (param $b i32)

    (local $x i32)
    (local $y i32)
    (local $offset i32)
    (local $fr i32)
    (local $fg i32)
    (local $fb i32)

    (local.set $y (i32.const 0))
    (block $ybreak (loop $yloop
      (br_if $ybreak (i32.ge_u (local.get $y) (local.get $h)))
      (local.set $x (i32.const 0))

      (block $xbreak (loop $xloop
        (br_if $xbreak (i32.ge_u (local.get $x) (local.get $w)))

        ;; scale color: component * (w - x) / w
        (local.set $fr (i32.div_u
          (i32.mul (local.get $r) (i32.sub (local.get $w) (local.get $x)))
          (local.get $w)))
        (local.set $fg (i32.div_u
          (i32.mul (local.get $g) (i32.sub (local.get $w) (local.get $x)))
          (local.get $w)))
        (local.set $fb (i32.div_u
          (i32.mul (local.get $b) (i32.sub (local.get $w) (local.get $x)))
          (local.ge

## Source

- Repository: `PWrWhiteHats/BtS-2026-Writeups`
- Path: `web/w/challenge/public/faq.html`
- Commit: `64019cc2850bad31610780ce87689b74d3dc3977`
- URL: https://github.com/PWrWhiteHats/BtS-2026-Writeups/blob/64019cc2850bad31610780ce87689b74d3dc3977/web/w/challenge/public/faq.html

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
