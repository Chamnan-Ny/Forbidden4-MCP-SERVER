# arm main

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-0B899E5D99A63427`
> Repository: WolvSec/WolvCTF-2026-Challenges-Public
> Original path: Rev/Motor City Hotwire/challenge/src/arm_main.c
> Source: https://github.com/WolvSec/WolvCTF-2026-Challenges-Public/blob/e9527b7edfdb1bf93d1f9874d2d8a84be1b3de54/Rev/Motor%20City%20Hotwire/challenge/src/arm_main.c
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** WolvCTF 2026 Challenges Public
**Difficulty:** 

## Description

ARM Thumb target harness for proto_a.c — NO embedded answer.
 *
 * Earlier draft baked a test vector ("27 02 F2D1C5D1") into .rodata, leaking the
 * key to `strings`. This version embeds NOTHING precomputed: the seed is a fixed
 * ECU constant (that's fine — the seed is public, the ECU sends it), and the key
 * is read at runtime. For a static-binary challenge with no live service, we read
 * the submitted key from a known memory location the harness exposes, OR (simpler
 * for distribution) the challenge ships as: binary + a captured seed; solver
 * computes key offline. Here we keep a runtime read path so nothing is precomputed.
 *
 * The distributable artifact is the stripped ELF; the solver reverses derive_key,
 * computes key for the published seed, and we verify via the companion checker.

## Concept

ARM Thumb target harness for proto_a.c — NO embedded answer.
 *
 * Earlier draft baked a test vector ("27 02 F2D1C5D1") into .rodata, leaking the
 * key to `strings`. This version embeds NOTHING precomputed: the seed is a fixed
 * ECU constant (that's fine — the seed is public, the ECU sends it), and the key
 * is read at runtime. For a static-binary challenge with no live service, we read
 * the submitted key from a known memory location the harness exposes, OR (simpler
 * for distribution) the challenge ships as: binary + a captured seed; solver
 * computes key offline. Here we keep a runtime read path so nothing is precomputed.
 *
 * The distributable artifact is the stripped ELF; the solver reverses derive_key,
 * computes key for the published seed, and we verify via the companion checker.

## Objective

Use the documented arm main script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- arm main
- reverse_engineering

## Tools

strings

## Phases

### analysis: Review the documented script

ARM Thumb target harness for proto_a.c — NO embedded answer.
 *
 * Earlier draft baked a test vector ("27 02 F2D1C5D1") into .rodata, leaking the
 * key to `strings`. This version embeds NOTHING precomputed: the seed is a fixed
 * ECU constant (that's fine — the seed is public, the ECU sends it), and the key
 * is read at runtime. For a static-binary challenge with no live service, we read
 * the submitted key from a known memory location the harness exposes, OR (simpler
 * for distribution) the challenge ships as: binary + a captured seed; solver
 * computes key offline. Here we keep a runtime read path so nothing is precomputed.
 *
 * The distributable artifact is the stripped ELF; the solver reverses derive_key,
 * computes key for the published seed, and we verify via the companion checker.

**Expected:** The script's inputs and assumptions match the target.

### exploitation: arm main

Run the documented arm main script with challenge-specific values.

```c
/* ARM Thumb target harness for proto_a.c — NO embedded answer.
 *
 * Earlier draft baked a test vector ("27 02 F2D1C5D1") into .rodata, leaking the
 * key to `strings`. This version embeds NOTHING precomputed: the seed is a fixed
 * ECU constant (that's fine — the seed is public, the ECU sends it), and the key
 * is read at runtime. For a static-binary challenge with no live service, we read
 * the submitted key from a known memory location the harness exposes, OR (simpler
 * for distribution) the challenge ships as: binary + a captured seed; solver
 * computes key offline. Here we keep a runtime read path so nothing is precomputed.
 *
 * The distributable artifact is the stripped ELF; the solver reverses derive_key,
 * computes key for the published seed, and we verify via the companion checker.
 */
#include 

void run_ecu(void);

/* Input is left EMPTY in the binary. A real deployment feeds the CAN frames in
 * at runtime. For the static challenge, the solver doesn't RUN this to win — they
 * reverse derive_key and compute the key. We still compile run_ecu in so the
 * algorithm + decrypt path are present and reachable in .text. */
static char inbuf[64];       /* zero-filled .bss, no answer embedded */
static int inpos = 0;
static char outbuf[256];
static int outpos = 0;

int uds_read_line(char *buf, int max){
    int n = 0;
    if (inbuf[inpos] == 0) return 0;
    while (inbuf[inpos] && inbuf[inpos] != '\n' && n > 4]; outbuf[outpos++] = h[b[i] & 0xF]; }
        if (outpos < 255) outbuf[outpos++] = ' ';
    }
}
int main(void){ run_ecu(); return outbuf[0]; }
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `WolvSec/WolvCTF-2026-Challenges-Public`
- Path: `Rev/Motor City Hotwire/challenge/src/arm_main.c`
- Commit: `e9527b7edfdb1bf93d1f9874d2d8a84be1b3de54`
- URL: https://github.com/WolvSec/WolvCTF-2026-Challenges-Public/blob/e9527b7edfdb1bf93d1f9874d2d8a84be1b3de54/Rev/Motor%20City%20Hotwire/challenge/src/arm_main.c

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
