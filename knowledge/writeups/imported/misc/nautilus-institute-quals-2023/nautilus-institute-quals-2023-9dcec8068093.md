# src

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-9744797D75210DF9`
> Repository: Nautilus-Institute/quals-2023
> Original path: ziggypop/src/main.c
> Source: https://github.com/Nautilus-Institute/quals-2023/blob/9d37e8d0aea3762d76c8b4ca36fce108627ce492/ziggypop/src/main.c
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** Quals 2023
**Difficulty:** 

## Description

include  include  include  include  define INPUT_SIZE 128 define ALARM_SECONDS 30

## Concept

include  include  include  include  define INPUT_SIZE 128 define ALARM_SECONDS 30

## Objective

Use the documented src script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- src
- miscellaneous

## Phases

### analysis: Review the documented script

include  include  include  include  define INPUT_SIZE 128 define ALARM_SECONDS 30

**Expected:** The script's inputs and assumptions match the target.

### exploitation: src

Run the documented src script with challenge-specific values.

```c
#include 
#include 
#include 
#include 

#define INPUT_SIZE 128
#define ALARM_SECONDS 30

void be_a_ctf_challenge() {
    setvbuf(stdout, NULL, _IONBF, 0);
    alarm(ALARM_SECONDS);
}

void rot13(char * s) {
    unsigned int i;
    unsigned int len_s = strlen(s);
    for (i = 0; i = 0x41) && (s[i]  0x5a) {
                s[i] -= 26;
            }
        }
        if ((s[i] >= 0x61) && (s[i]  0x7a) {
                s[i] -= 26;
            }
        }
    }
}

int main() {
    be_a_ctf_challenge();

    puts("Hello challenger, enter your payload below:");

    char input[INPUT_SIZE];

    fgets(input, INPUT_SIZE, stdin);
    rot13(input);

    return system(input);
}
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `Nautilus-Institute/quals-2023`
- Path: `ziggypop/src/main.c`
- Commit: `9d37e8d0aea3762d76c8b4ca36fce108627ce492`
- URL: https://github.com/Nautilus-Institute/quals-2023/blob/9d37e8d0aea3762d76c8b4ca36fce108627ce492/ziggypop/src/main.c

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
