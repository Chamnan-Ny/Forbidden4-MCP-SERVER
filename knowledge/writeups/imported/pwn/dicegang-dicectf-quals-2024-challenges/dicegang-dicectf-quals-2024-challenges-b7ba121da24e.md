# src

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-BE43D84EFB53E3AE`
> Repository: dicegang/dicectf-quals-2024-challenges
> Original path: pwn/boogie-woogie/src/main.c
> Source: https://github.com/dicegang/dicectf-quals-2024-challenges/blob/d7f5441edb95f3a98cb49e61b1a608938dacb2a0/pwn/boogie-woogie/src/main.c
> License: GPL
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `general`
**Platform:** Dicectf Quals 2024 Challenges
**Difficulty:** 

## Description

include  include  include  include  include  include "art.h"

## Concept

include  include  include  include  include  include "art.h"

## Objective

Use the documented src script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- src
- binary_exploitation

## Phases

### analysis: Review the documented script

include  include  include  include  include  include "art.h"

**Expected:** The script's inputs and assumptions match the target.

### exploitation: src

Run the documented src script with challenge-specific values.

```c
#include 
#include 
#include 
#include 
#include 

// generate art.h with echo "const unsigned char __art[] = {$((ascii-image-converter ./aoi-todo.webp  --color --dither --braille --width 80; echo -ne "\x00") | xxd -i)};" > art.h
#include "art.h"

char data[] = {"Listen closely, cursed spirit. There is no way you do not know this. An arm is\nmerely a decoration. The act of applause is an acclamation of the soul!"};

void clap(size_t a, size_t b)
{
    data[a] ^= data[b];
    data[b] ^= data[a];
    data[a] ^= data[b];
}

// gcc main.c -o boogie-woogie
int main()
{
    // set line buffering. comment this to let libc decide when to buffer (based on pty)
    // setvbuf(dlsym(NULL, "stdout"), NULL, _IOLBF, 0);

    printf("%s\n", __art);
    printf("\x1b[0;33mEven this cursed spirit uses Black Flash. The one who is now being left behind\nis me. You’ve gotten strong, brother. Are you gonna just sit still, \x1b[4;33mAoi Todo\x1b[0;33m?!\nAre you gonna let your brother feel alone again, \x1b[4;33mAoi Todo\x1b[0;33m?!\x1b[0m\n\n");
    while (data[0])
    {
        size_t a, b = 0;
        printf("\n\x1b[31;49;1;4m%s\x1b[0m\n\n\n", data);

        printf("The sound of \x1b[0;33mgion shoja bells\x1b[0m echoes the impermanence of all things. The color\nof \x1b[0;33msala flowers\x1b[0m reveals the truth that the prosperous must decline. \x1b[4;33mHowever\x1b[0m! We\nare the exception:\n");
        scanf("%zu %zu", &a, &b);
        clap(a, b);
    }
}
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `dicegang/dicectf-quals-2024-challenges`
- Path: `pwn/boogie-woogie/src/main.c`
- Commit: `d7f5441edb95f3a98cb49e61b1a608938dacb2a0`
- URL: https://github.com/dicegang/dicectf-quals-2024-challenges/blob/d7f5441edb95f3a98cb49e61b1a608938dacb2a0/pwn/boogie-woogie/src/main.c

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
