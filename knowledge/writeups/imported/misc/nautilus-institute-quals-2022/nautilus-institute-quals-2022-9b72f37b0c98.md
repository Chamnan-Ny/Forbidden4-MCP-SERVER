# crackme

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-5C8BE82A09BE7195`
> Repository: Nautilus-Institute/quals-2022
> Original path: not-so-advanced/source/crackme.c
> Source: https://github.com/Nautilus-Institute/quals-2022/blob/b71ad8a555dea27498fa5173c0489333ddfb9359/not-so-advanced/source/crackme.c
> License: MIT
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Quals 2022
**Difficulty:** 

## Description

include  include  include  define REG_SOUNDCNT_X      (*(volatile u16*)0x04000084) define REG_SOUNDCNT_L      (*(volatile u16*)0x04000080) define REG_SOUNDCNT_H      (*(volatile u16*)0x04000082) define REG_SOUND1CNT_L     (*(volatile u16*)0x04000060) define REG_SOUND1CNT_H     (*(volatile u16*)0x04000062)

## Concept

include  include  include  define REG_SOUNDCNT_X      (*(volatile u16*)0x04000084) define REG_SOUNDCNT_L      (*(volatile u16*)0x04000080) define REG_SOUNDCNT_H      (*(volatile u16*)0x04000082) define REG_SOUND1CNT_L     (*(volatile u16*)0x04000060) define REG_SOUND1CNT_H     (*(volatile u16*)0x04000062)

## Objective

Use the documented crackme script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- crackme
- miscellaneous

## Phases

### analysis: Review the documented script

include  include  include  define REG_SOUNDCNT_X      (*(volatile u16*)0x04000084) define REG_SOUNDCNT_L      (*(volatile u16*)0x04000080) define REG_SOUNDCNT_H      (*(volatile u16*)0x04000082) define REG_SOUND1CNT_L     (*(volatile u16*)0x04000060) define REG_SOUND1CNT_H     (*(volatile u16*)0x04000062)

**Expected:** The script's inputs and assumptions match the target.

### exploitation: crackme

Run the documented crackme script with challenge-specific values.

```c
#include 
#include 
#include 

char chars[] = { 'a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j',
                 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't',
                 'u', 'v', 'w', 'x', 'y', 'z', '_'};

int inds[] = { -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, // 0-f
               -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, // 10-1f
               -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, // 20-2f
               -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, // 30-3f
               -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, // 40-4f
               -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, 26, // 50-5f
               -1,  0,  1,  2,  3,  4,  5,  6,  7,  8,  9, 10, 11, 12, 13, 14, // 60-6f
               15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, -1, -1, -1, -1, -1, // 70-7f
               -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, // 80-8f
               -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, // 90-9f
               -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, // a0-af
               -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, // b0-bf
               -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, // c0-cf
               -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, // d0-df
               -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, // e0-ef
               -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1 }; // f0-ff

#define REG_SOUNDCNT_X      (*(volatile u16*)0x04000084)
#define REG_SOUNDCNT_L      (*(volatile u16*)0x04000080)
#define REG_SOUNDCNT_H      (*(volatile u16*)0x04000082)
#define REG_SOUND1CNT_L     (*(volatile u16*)0x04000060)
#define REG_SOUND1CNT_H     (*(volatile u16*)0x04000062)
#define REG_SOUND1CNT_X     (*(volatile u16*)0x04000064)

#define REG_KEYINPUT        (*(volatile u16*)0x04000130)
#define KEY_A               (1 0 ) {
                index--;
            }

            printit(program);
        }
        else if (keys_up & KEY_RIGHT) {
            if ( index < 40 ) {
                index++;    
            }

            if ( program[index] == 0 ) {
                program[index] = 'a';
            }
            printit(program);
        }
        else if (keys_up & KEY_UP) {
            // Get the index in the character sets of the current character
            t = inds[(u8)program[index]];

            // Move it to the next one, wrapping if necessary
            if ( t == 26 ) {
                t = 0;
            } else {
                t = t + 1;
            }

            program[index] = chars[t];
            printit(program);
        }
        else if (keys_up & KEY_DOWN) {
            // Get the index in the character sets of the current character
            t = inds[(u8)program[index]];

            if ( t == 0 ) {
                t = 26;
            } else {
                t = t - 1;
            }

            program[index] = chars[t];
            printit(program);
        }
        else if (keys_up & KEY_START) {
            return;
        }
    }
}

void beep() {
    REG_SOUNDCNT_X = 0x0080;
    REG_SOUNDCNT_L = 0x1177;
    REG_SOUNDCNT_H = 0x0002;
    REG_SOUND1CNT_L = 0x0056;
    REG_SOUND1CNT_H = 0xf780;
    REG_SOUND1CNT_X = 0x8400;
}

int main(void) {
    consoleDemoInit();

    puts("Read the code, should be easy\n");

    char program[PROGRAM_SIZE + 1]; // It's 1 bigger so they get 256 characters of code.
    program[PROGRAM_SIZE] = 0; // We add an extra 0 on the end so that the interpreter won't run off the end of the program.

    read_in_flag(program);

    puts("Checking it out\n");
    if ( doit(program) == 0x12e1 ) {
        puts("That works");
    } else {
        puts("Nope");
    }

    return 0;
}
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `Nautilus-Institute/quals-2022`
- Path: `not-so-advanced/source/crackme.c`
- Commit: `b71ad8a555dea27498fa5173c0489333ddfb9359`
- URL: https://github.com/Nautilus-Institute/quals-2022/blob/b71ad8a555dea27498fa5173c0489333ddfb9359/not-so-advanced/source/crackme.c

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
