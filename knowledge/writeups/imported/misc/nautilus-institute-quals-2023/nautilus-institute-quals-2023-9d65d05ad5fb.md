# Memory

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-E62F869763704F19`
> Repository: Nautilus-Institute/quals-2023
> Original path: crackme.tscript.dso/elvm/tools/wmc/src/crt/Memory.c
> Source: https://github.com/Nautilus-Institute/quals-2023/blob/9d37e8d0aea3762d76c8b4ca36fce108627ce492/crackme.tscript.dso/elvm/tools/wmc/src/crt/Memory.c
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Quals 2023
**Difficulty:** 

## Description

include  include  include  include  include  include "Memory.h" include "Util.h" define AS_INDEX(head)  ((head) / BITSIZE(Cell)) define AS_OFFSET(head) ((head) % BITSIZE(Cell))

## Concept

include  include  include  include  include  include "Memory.h" include "Util.h" define AS_INDEX(head)  ((head) / BITSIZE(Cell)) define AS_OFFSET(head) ((head) % BITSIZE(Cell))

## Objective

Use the documented Memory script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- Memory
- miscellaneous

## Phases

### analysis: Review the documented script

include  include  include  include  include  include "Memory.h" include "Util.h" define AS_INDEX(head)  ((head) / BITSIZE(Cell)) define AS_OFFSET(head) ((head) % BITSIZE(Cell))

**Expected:** The script's inputs and assumptions match the target.

### exploitation: Memory

Run the documented Memory script with challenge-specific values.

```c
#include 
#include 
#include 
#include 
#include 

#include "Memory.h"
#include "Util.h"

#define AS_INDEX(head)  ((head) / BITSIZE(Cell))
#define AS_OFFSET(head) ((head) % BITSIZE(Cell))

int
MemInit(
    Memory *State,
    Cell *RawMemory,
    uint64_t RawMemorySize
    )
{
    int status = 0;

    if (State == NULL)
    {
        status = ENV_BADPTR;
        WmWarnx("NULL MemInit pointer");
        goto Bail;
    }

    memset(State, 0, sizeof(*State));
    State->memory = RawMemory;
    State->memorySize = RawMemorySize;
    {
        // Place head in the middle of memory
        //State->head = (State->memorySize * BITSIZE(Cell)) / 2;
        State->head = 0;
    }
    // Ensure the cache head is different. This signals that the cache is
    // invalid.
    State->cache.head = !State->head;

    status = 0;

Bail:
    return status;
}

void
MemAccess(
    Memory *State
    )
{
    assert(AS_INDEX(State->head) >= 0 && "Ensure head hasn't fallen off the left side of the tape.");
    assert(AS_INDEX(State->head) memorySize && "Ensure head hasn't fallen off the right side of the tape.");

    if (State->cache.dirty)
    {
        State->memory[AS_INDEX(State->cache.head)] = State->cache.value;
        State->cache.dirty = false;
    }

    State->cache.head = State->head;
    State->cache.value = State->memory[AS_INDEX(State->cache.head)];
}

void
MemSync(
    Memory *State
    )
{
    if (AS_INDEX(State->head) != AS_INDEX(State->cache.head))
    {
        MemAccess(State);
    }
}

void
MemWrite(
    Memory *State,
    bool Bit
    )
{
    MemSync(State);

    uint8_t offset = AS_OFFSET(State->head);
    uint64_t bit = (Bit != false);

    State->cache.value &= ~(1UL cache.value |= bit cache.dirty = true;
}

bool
MemRead(
    Memory *State
    )
{
    MemSync(State);

    uint8_t offset = AS_OFFSET(State->head);
    return (State->cache.value & (1UL << offset)) != 0;
}
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `Nautilus-Institute/quals-2023`
- Path: `crackme.tscript.dso/elvm/tools/wmc/src/crt/Memory.c`
- Commit: `9d37e8d0aea3762d76c8b4ca36fce108627ce492`
- URL: https://github.com/Nautilus-Institute/quals-2023/blob/9d37e8d0aea3762d76c8b4ca36fce108627ce492/crackme.tscript.dso/elvm/tools/wmc/src/crt/Memory.c

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
