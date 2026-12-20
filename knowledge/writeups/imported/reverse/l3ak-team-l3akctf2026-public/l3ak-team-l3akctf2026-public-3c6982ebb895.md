# loader

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-2818A468B7FBF71F`
> Repository: L3AK-TEAM/L3akCTF2026-public
> Original path: rev/omega/src/host/vm/loader.c
> Source: https://github.com/L3AK-TEAM/L3akCTF2026-public/blob/ef5544013db8fd89ad49bac55544f9c0ad12d755/rev/omega/src/host/vm/loader.c
> License: MIT
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** L 3 AkCTF 2026 Public
**Difficulty:** 

## Description

loader.c -- load a PRX (PRISM Executable) image into the guest memory.

## Concept

loader.c -- load a PRX (PRISM Executable) image into the guest memory.

## Objective

Use the documented loader script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- loader
- reverse_engineering

## Tools

file

## Phases

### analysis: Review the documented script

loader.c -- load a PRX (PRISM Executable) image into the guest memory.

**Expected:** The script's inputs and assumptions match the target.

### exploitation: loader

Run the documented loader script with challenge-specific values.

```c
/* loader.c -- load a PRX (PRISM Executable) image into the guest memory. */
#include "prismvm.h"
#include 
#include 
#include 

#define PRX_VERSION 1
#define PRX_HDR_SIZE 0x30u /* 48-byte header; phdr table starts here    */
#define PRX_PH_SIZE 0x10u  /* 16 bytes per program header               */
#define PRX_SPILLOVER 0xFFFFFFFFu /* p_filesz sentinel: map p_offset .. EOF */
#define PRX_FLAG_HAS_GP 0x01u /* e_flags bit 0: e_gp is valid               */

#define STACK_TOP 0x7ffff000u /* top of the VM-owned stack ($sp)            */

static uint32_t rd32(const uint8_t *p) {
    return (uint32_t)p[0] | ((uint32_t)p[1]  (uint64_t)sz) {
        // fprintf(stderr, "program-header table exceeds file\n");
        return -1;
    }

    uint32_t max_end = 0;
    for (unsigned i = 0; i  (uint64_t)sz) {
            // fprintf(stderr, "segment %u: offset past EOF\n", i);
            return -1;
        }

        /* Spillover: maps p_offset .. EOF. */
        uint32_t eff_filesz =
            (p_filesz == PRX_SPILLOVER) ? (uint32_t)sz - p_offset : p_filesz;
        if ((uint64_t)p_offset + eff_filesz > (uint64_t)sz) {
            // fprintf(stderr, "segment %u: extends past EOF\n", i);
            return -1;
        }

        /* Copy eff_filesz file bytes, then zero-fill the VA span tail (bss). */
        mmu_write_block(c, p_vaddr, buf + p_offset, eff_filesz);
        uint32_t va_span = eff_filesz > p_memsz ? eff_filesz : p_memsz;
        if (va_span > eff_filesz)
            mmu_zero(c, p_vaddr + eff_filesz, va_span - eff_filesz);

        if (p_vaddr + va_span > max_end)
            max_end = p_vaddr + va_span;
    }

    c->pc = e_entry;
    c->next_pc = e_entry + 4;
    if (e_flags & PRX_FLAG_HAS_GP)
        c->reg[28] = e_gp;
    c->brk_min = c->brk_cur = (max_end + PAGE_MASK) & ~PAGE_MASK;
    return 0;
}

/* Read a PRX from disk and map it (thin wrapper over load_prx_mem). */
int load_prx(CPU *c, const char *path) {
    FILE *f = fopen(path, "rb");
    if (!f) {
        perror("open");
        return -1;
    }
    fseek(f, 0, SEEK_END);
    long sz = ftell(f);
    fseek(f, 0, SEEK_SET);
    if (sz reg[29] = STACK_TOP; /* 16-byte aligned, grows down */
}
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `L3AK-TEAM/L3akCTF2026-public`
- Path: `rev/omega/src/host/vm/loader.c`
- Commit: `ef5544013db8fd89ad49bac55544f9c0ad12d755`
- URL: https://github.com/L3AK-TEAM/L3akCTF2026-public/blob/ef5544013db8fd89ad49bac55544f9c0ad12d755/rev/omega/src/host/vm/loader.c

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
