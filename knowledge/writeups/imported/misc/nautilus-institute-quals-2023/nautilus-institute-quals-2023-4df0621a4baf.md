# ProgramCtx

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-16F8B880CEC739AC`
> Repository: Nautilus-Institute/quals-2023
> Original path: crackme.tscript.dso/elvm/tools/wmc/src/crt/ProgramCtx.c
> Source: https://github.com/Nautilus-Institute/quals-2023/blob/9d37e8d0aea3762d76c8b4ca36fce108627ce492/crackme.tscript.dso/elvm/tools/wmc/src/crt/ProgramCtx.c
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** Quals 2023
**Difficulty:** 

## Description

include  include  include  include "ProgramCtx.h" include "Util.h" define WORD_WIDTH  16 define BYTE_WIDTH  8

## Concept

include  include  include  include "ProgramCtx.h" include "Util.h" define WORD_WIDTH  16 define BYTE_WIDTH  8

## Objective

Use the documented ProgramCtx script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- ProgramCtx
- miscellaneous

## Phases

### analysis: Review the documented script

include  include  include  include "ProgramCtx.h" include "Util.h" define WORD_WIDTH  16 define BYTE_WIDTH  8

**Expected:** The script's inputs and assumptions match the target.

### exploitation: ProgramCtx

Run the documented ProgramCtx script with challenge-specific values.

```c
#include 
#include 
#include 

#include "ProgramCtx.h"
#include "Util.h"

// N.B., This is TIGHTLY coupled with the actual implemention of the compiler
// in elc/target/wm.c. This isn't too big of a deal but something to keep in
// mind.

#define WORD_WIDTH  16
#define BYTE_WIDTH  8

typedef struct _Word {
    uint8_t Data[WORD_WIDTH / BYTE_WIDTH];
} Word;

typedef struct _Control {
    Word Status;
    Word Data;
    Word Address;
    Word Temp; // Copy the working byte here to test for zero
} Control;

typedef struct _Block {
    Control Ctl;
    Word Values[256];
} Block;

void
DumpMemory(
    Memory *Mem
    )
{
    WmPrint("Tape head: %lu\n", Mem->head);
    // TODO Dump cache too maybe

    uint16_t *reg = (uint16_t*) Mem->memory;
    WmPrint("RA: %04x\n", reg[0]);
    WmPrint("RB: %04x\n", reg[1]);
    WmPrint("RC: %04x\n", reg[2]);
    WmPrint("RD: %04x\n", reg[3]);
    WmPrint("BP: %04x\n", reg[4]);
    WmPrint("SP: %04x\n", reg[5]);
    WmPrint("PC: %04x\n", reg[6]);
    WmPrint("CondPC: %04x\n", reg[7]);
    WmPrint("Flags: %04x {", reg[8]);
    {
        if (reg[8] & (1U Values[0], sizeof(block->Values)))
        {
            //WmPrint("Block %d: empty\n", i);
        }
        else
        {
            ptrdiff_t offset_ptr = ((uint8_t*) block) - ((uint8_t*) &reg[0]);
            uint64_t offset = ((uint64_t) offset_ptr) * 8;
            WmPrint("Block %d (&%lu/0x%lx): ", i, offset, offset);

            {
                uint16_t status = *(uint16_t*) &block->Ctl.Status.Data[0];

                WmPrint("status: {");
                if (status & (1 Ctl.Data.Data[0],
                *(uint16_t*) &block->Ctl.Address.Data[0],
                *(uint16_t*) &block->Ctl.Temp.Data[0]);

            hexdump("Values", &block->Values[0], sizeof(block->Values));
        }
    }
}

void
DumpBitBuffer(
    BitBuffer *Buf
    )
{
    uint64_t i, offset;

    assert(Buf->BitOffset Buffer));

    WmPrint("Buffer: ");
    for (i = 0; i Buffer); ++i)
    {
        offset = BITSIZE(Buf->Buffer) - i - 1;

        uint64_t bit = Buf->Buffer & (1 BitOffset)
        {
            WmPrint("[%lu]", bit);
        }
        else
        {
            WmPrint("%lu", bit);
        }
    }
    WmPrint("\n");
}

void
DumpIo(
    IoBuffer *Io
    )
{
    WmPrint("Input ");
    DumpBitBuffer(&Io->In);

    WmPrint("Output ");
    DumpBitBuffer(&Io->Out);
}

void
Debug(
    Environment *Env
    )
{
    DumpIo(&Env->io);

    MemAccess(&Env->memory);
    DumpMemory(&Env->memory);

    Breakpoint();
}

#pragma clang diagnostic push
#pragma clang diagnostic ignored "-Wunused-label"
void
Program(
    Environment *Env
    )
{
#include "Program.h"

Bail:
    (void) 0;
}
#pragma clang diagnostic pop
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `Nautilus-Institute/quals-2023`
- Path: `crackme.tscript.dso/elvm/tools/wmc/src/crt/ProgramCtx.c`
- Commit: `9d37e8d0aea3762d76c8b4ca36fce108627ce492`
- URL: https://github.com/Nautilus-Institute/quals-2023/blob/9d37e8d0aea3762d76c8b4ca36fce108627ce492/crackme.tscript.dso/elvm/tools/wmc/src/crt/ProgramCtx.c

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
