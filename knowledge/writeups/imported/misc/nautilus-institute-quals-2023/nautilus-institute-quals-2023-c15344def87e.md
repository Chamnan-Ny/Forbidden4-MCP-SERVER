# Util

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-64E32AECDE863ACC`
> Repository: Nautilus-Institute/quals-2023
> Original path: crackme.tscript.dso/elvm/tools/wmc/src/crt/Util.c
> Source: https://github.com/Nautilus-Institute/quals-2023/blob/9d37e8d0aea3762d76c8b4ca36fce108627ce492/crackme.tscript.dso/elvm/tools/wmc/src/crt/Util.c
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** Quals 2023
**Difficulty:** 

## Description

include  include  include  include  include  include  include "Util.h"

## Concept

include  include  include  include  include  include  include "Util.h"

## Objective

Use the documented Util script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- Util
- miscellaneous

## Phases

### analysis: Review the documented script

include  include  include  include  include  include  include "Util.h"

**Expected:** The script's inputs and assumptions match the target.

### exploitation: Util

Run the documented Util script with challenge-specific values.

```c
#include 
#include 
#include 

#include 
#include 
#include 

#include "Util.h"

void
asciify(
    unsigned char *ascii,
    int byte_len
    )
{
    int i;

    for (i = 0; i  0x7e))
            ascii[i] = '.';
    }
}

void
enhex(
    unsigned char *hexed,
    int hex_size,
    unsigned char *buf,
    int buf_len
    )
{
    int i;

    for (i = 0; i < buf_len; ++i) {
        char tmp[4];
        char *space = (i == 0) ? "" : " ";
        snprintf(tmp, sizeof(tmp), "%s%02x", space, buf[i]);
        strncat((char *)hexed, tmp, hex_size);
    }
}

int
all_zero(
    void *Buf,
    int len
    )
{
    unsigned char *buf = (unsigned char *) Buf;
    int i, isNonZero = 0;
    for (i = 0; i < len; ++i) {
        isNonZero |= buf[i];
    }
    return !isNonZero;
}

void
hexdump(
    char *desc,
    void *addr,
    int len
    )
{
#define BYTE_LEN        (16)
// each byte is two characters (00-FF), plus the whitespace inbetween (BYTE_LEN
// - 1 spaces)
#define BYTE_LEN_HEXED  (BYTE_LEN*2 + BYTE_LEN - 1)

    int i, isZero, beenZero, byte_len, hex_len;
    unsigned char bytes[BYTE_LEN+1], hexed[BYTE_LEN_HEXED+1];
    unsigned char *pc = (unsigned char*)addr;

    if (desc != NULL) {
        WmPrint("%s:\n", desc);
    }

    beenZero = 0;
    for (i = 0; i < len; i += byte_len) {
        hex_len = BYTE_LEN_HEXED;
        byte_len = MIN(BYTE_LEN, len - i);

        hexed[0] = '\0';
        memcpy(bytes, &pc[i], byte_len);
        isZero = all_zero(bytes, byte_len);
        enhex(hexed, hex_len, bytes, byte_len);
        asciify(bytes, byte_len);

        if (!isZero) {
            beenZero = 0;
        }

        if (!beenZero) {
            hexed[hex_len] = '\0';
            bytes[byte_len] = '\0';
            WmPrint("%04x  %-*s  %*s\n", i, hex_len, hexed, byte_len, bytes);

            if (isZero) {
                beenZero = 1;
                WmPrint("*\n");
            }
        }
    }
    WmPrint("%04x\n", i);
}

void
hexdump_only(
    char *desc,
    void *addr,
    int len
    )
{
#define BYTE_LEN        (16)
// each byte is two characters (00-FF), plus the whitespace inbetween (BYTE_LEN
// - 1 spaces)
#define BYTE_LEN_HEXED  (BYTE_LEN*2 + BYTE_LEN - 1)

    int i, byte_len, hex_len;
    unsigned char hexed[BYTE_LEN_HEXED+1];
    unsigned char *pc = (unsigned char*)addr;

    if (desc != NULL) {
        WmPrint("%s:\n", desc);
    }

    for (i = 0; i < len; i += byte_len) {
        hex_len = BYTE_LEN_HEXED;
        byte_len = MIN(BYTE_LEN, len - i);

        hexed[0] = '\0';
        enhex(hexed, hex_len, &pc[i], byte_len);
        hexed[hex_len] = '\0';

        WmPrint("%04x  %-*s\n", i, hex_len, hexed);
    }
    WmPrint("%04x\n", i);
}

inline
void
Breakpoint(
    void
    )
{
    char *envDbg = getenv("DEBUG");

    if (envDbg != NULL)
    {
        __builtin_debugtrap();
        //__asm__("int $3");
    }
}
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `Nautilus-Institute/quals-2023`
- Path: `crackme.tscript.dso/elvm/tools/wmc/src/crt/Util.c`
- Commit: `9d37e8d0aea3762d76c8b4ca36fce108627ce492`
- URL: https://github.com/Nautilus-Institute/quals-2023/blob/9d37e8d0aea3762d76c8b4ca36fce108627ce492/crackme.tscript.dso/elvm/tools/wmc/src/crt/Util.c

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
