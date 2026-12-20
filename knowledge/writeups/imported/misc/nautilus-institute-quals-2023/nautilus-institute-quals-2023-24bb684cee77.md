# crt

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-5CBC5E3154C81F46`
> Repository: Nautilus-Institute/quals-2023
> Original path: crackme.tscript.dso/elvm/tools/wmc/src/crt/Main.c
> Source: https://github.com/Nautilus-Institute/quals-2023/blob/9d37e8d0aea3762d76c8b4ca36fce108627ce492/crackme.tscript.dso/elvm/tools/wmc/src/crt/Main.c
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Quals 2023
**Difficulty:** 

## Description

include  include  include  include "IoBuffer.h" include "Memory.h" include "Environment.h" include "ProgramCtx.h" include

## Concept

include  include  include  include "IoBuffer.h" include "Memory.h" include "Environment.h" include "ProgramCtx.h" include

## Objective

Use the documented crt script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- crt
- miscellaneous

## Phases

### analysis: Review the documented script

include  include  include  include "IoBuffer.h" include "Memory.h" include "Environment.h" include "ProgramCtx.h" include

**Expected:** The script's inputs and assumptions match the target.

### exploitation: crt

Run the documented crt script with challenge-specific values.

```c
#include 
#include 
#include 

#include "IoBuffer.h"
#include "Memory.h"
#include "Environment.h"
#include "ProgramCtx.h"

#include 

void
DisableBuffering(
    void
    )
{
    struct termios term;

    //
    // Disable all buffering
    //

    setvbuf(stdin, NULL, _IONBF, 0);
    setvbuf(stdout, NULL, _IONBF, 0);

    tcgetattr(0, &term);
    term.c_lflag &= ~ICANON;
    tcsetattr(0, TCSANOW, &term);
}

int
main(
    void
    )
{
    int status;
    Cell *rawMemory;
    IoBufferConfig io;
    Environment env;

    status = 0;

    rawMemory = malloc(MEMORY_SIZE);
    if (rawMemory == NULL)
    {
        status = 1;
        WmWarn("Unable to allocate memory");
        goto Bail;
    }
    memset(rawMemory, 0, MEMORY_SIZE);

    io.GetByte = (GetByteFn) getc;
    io.GetContext = stdin;
    io.PutByte = (PutByteFn) putc;
    io.PutContext = stdout;
    DisableBuffering();

    CHECK(status = EnvironmentInit(&env, &io, rawMemory, MEMORY_SIZE));

    Program(&env);
#if defined(PRINT_STATE_AT_EXIT)
    {
        WmPrint("\n========\nFinal state:\n");
        MemAccess(&env.memory);
        DumpMemory(&env.memory);
        WmPrint("\n========\n\n");
    }
#endif

Bail:
    return (status != 0);
}
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `Nautilus-Institute/quals-2023`
- Path: `crackme.tscript.dso/elvm/tools/wmc/src/crt/Main.c`
- Commit: `9d37e8d0aea3762d76c8b4ca36fce108627ce492`
- URL: https://github.com/Nautilus-Institute/quals-2023/blob/9d37e8d0aea3762d76c8b4ca36fce108627ce492/crackme.tscript.dso/elvm/tools/wmc/src/crt/Main.c

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
