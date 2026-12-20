# resort

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-58EDBB7C798CAA71`
> Repository: dicegang/dicectf-quals-2025-challenges
> Original path: pwn/r2uwu2s-resort/resort.c
> Source: https://github.com/dicegang/dicectf-quals-2025-challenges/blob/0dc2f550a9c7666f11c4fa85efb313292dd518df/pwn/r2uwu2s-resort/resort.c
> License: GPL
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `general`
**Platform:** Dicectf Quals 2025 Challenges
**Difficulty:** 

## Description

include  include  include  include  include  include  define ANSI_RESET "\x1b[0m" define ANSI_COLOR(x) "\x1b[0;" x "m" define ANSI_RED ANSI_COLOR("31") define ANSI_GREEN ANSI_COLOR("32") define ANSI_YELLOW ANSI_COLOR("33") define ANSI_BLUE ANSI_COLOR("34") define ANSI_MAGENTA ANSI_COLOR("35") define ANSI_CYAN ANSI_COLOR("36") define ANSI_WHITE ANSI_COLOR("37") define ANSI_BRIGHT_RED ANSI_COLOR("91") define ANSI_BRIGHT_GREEN ANSI_COLOR("92") define ANSI_BRIGHT_YELLOW ANSI_COLOR("93") define ANSI_BRIGHT_BLUE ANSI_COLOR("94") define ANSI_BRIGHT_MAGENTA ANSI_COLOR("95") define ANSI_BRIGHT_CYAN ANSI_COLOR("96") define ANSI_BRIGHT_WHITE ANSI_COLOR("97") define ANSI_ERASE "\x1b[2J" define sleep_ms(x) usleep(x * 1000)

## Concept

include  include  include  include  include  include  define ANSI_RESET "\x1b[0m" define ANSI_COLOR(x) "\x1b[0;" x "m" define ANSI_RED ANSI_COLOR("31") define ANSI_GREEN ANSI_COLOR("32") define ANSI_YELLOW ANSI_COLOR("33") define ANSI_BLUE ANSI_COLOR("34") define ANSI_MAGENTA ANSI_COLOR("35") define ANSI_CYAN ANSI_COLOR("36") define ANSI_WHITE ANSI_COLOR("37") define ANSI_BRIGHT_RED ANSI_COLOR("91") define ANSI_BRIGHT_GREEN ANSI_COLOR("92") define ANSI_BRIGHT_YELLOW ANSI_COLOR("93") define ANSI_BRIGHT_BLUE ANSI_COLOR("94") define ANSI_BRIGHT_MAGENTA ANSI_COLOR("95") define ANSI_BRIGHT_CYAN ANSI_COLOR("96") define ANSI_BRIGHT_WHITE ANSI_COLOR("97") define ANSI_ERASE "\x1b[2J" define sleep_ms(x) usleep(x * 1000)

## Objective

Use the documented resort script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- resort
- binary_exploitation

## Phases

### analysis: Review the documented script

include  include  include  include  include  include  define ANSI_RESET "\x1b[0m" define ANSI_COLOR(x) "\x1b[0;" x "m" define ANSI_RED ANSI_COLOR("31") define ANSI_GREEN ANSI_COLOR("32") define ANSI_YELLOW ANSI_COLOR("33") define ANSI_BLUE ANSI_COLOR("34") define ANSI_MAGENTA ANSI_COLOR("35") define ANSI_CYAN ANSI_COLOR("36") define ANSI_WHITE ANSI_COLOR("37") define ANSI_BRIGHT_RED ANSI_COLOR("91") define ANSI_BRIGHT_GREEN ANSI_COLOR("92") define ANSI_BRIGHT_YELLOW ANSI_COLOR("93") define ANSI_BRIGHT_BLUE ANSI_COLOR("94") define ANSI_BRIGHT_MAGENTA ANSI_COLOR("95") define ANSI_BRIGHT_CYAN ANSI_COLOR("96") define ANSI_BRIGHT_WHITE ANSI_COLOR("97") define ANSI_ERASE "\x1b[2J" define sleep_ms(x) usleep(x * 1000)

**Expected:** The script's inputs and assumptions match the target.

### exploitation: resort

Run the documented resort script with challenge-specific values.

```c
#include 
#include 
#include 
#include 
#include 
#include 

#define ANSI_RESET "\x1b[0m"
#define ANSI_COLOR(x) "\x1b[0;" x "m"
#define ANSI_RED ANSI_COLOR("31")
#define ANSI_GREEN ANSI_COLOR("32")
#define ANSI_YELLOW ANSI_COLOR("33")
#define ANSI_BLUE ANSI_COLOR("34")
#define ANSI_MAGENTA ANSI_COLOR("35")
#define ANSI_CYAN ANSI_COLOR("36")
#define ANSI_WHITE ANSI_COLOR("37")
#define ANSI_BRIGHT_RED ANSI_COLOR("91")
#define ANSI_BRIGHT_GREEN ANSI_COLOR("92")
#define ANSI_BRIGHT_YELLOW ANSI_COLOR("93")
#define ANSI_BRIGHT_BLUE ANSI_COLOR("94")
#define ANSI_BRIGHT_MAGENTA ANSI_COLOR("95")
#define ANSI_BRIGHT_CYAN ANSI_COLOR("96")
#define ANSI_BRIGHT_WHITE ANSI_COLOR("97")
#define ANSI_ERASE "\x1b[2J"

#define sleep_ms(x) usleep(x * 1000)

typedef struct {
  int8_t hp;
} dustbunny;

void print_bunny(dustbunny* bunny, char paw) {
  if (bunny->hp > 50) {
    printf("%1$c{ ^^ }%1$c", paw);
  } else if (bunny->hp > 0) {
    printf("%1$c{ oo }%1$c", paw);
  } else {
    printf("%1$c{ xx }%1$c", paw);
  }
}

void print_ui(char* msg, dustbunny bunnies[static 3], uint8_t hp, uint8_t mp) {
  printf(
    ANSI_BRIGHT_RED \
    "                                        \n" \
    "  +==================================+  \n" \
    "  |                                  |  \n" \
    "  | "
  );
  printf("%-32s", msg);
  printf(
    " |  \n" \
    "  |                                  |  \n" \
    "  |     "
  );
  print_bunny(&bunnies[0], '*');
  print_bunny(&bunnies[1], '\'');
  print_bunny(&bunnies[2], '.');
  printf(
    "     |  \n" \
    "  |                                  |  \n" \
    "  +==================================+  \n" \
    "  |                                  |  \n" \
    "  | r2uwu2 @ "
  );
  printf("%-23p", &print_ui);
  printf(
    " |  \n" \
    "  | ------ HP ["
  );
  for (uint8_t i = 0; i  ", items[item]);
    fflush(stdout);
    if (scanf("%d%*[^\n]", &choice) == 0) {
      puts("bad input >:(");
      fflush(stdout);
      return 1;
    }

    uint8_t dmg;
    if (item == 3) {
      bunnies[choice - 1].hp = 0;
    } else {
      dmg = rand() % 255;
      bunnies[choice - 1].hp -= dmg;
    }

    hp -= 1;
    if (bunnies[choice - 1].hp <= 0) {
      sprintf(msg, "Bunny %d has fallen!", choice);
    } else {
      sprintf(msg, "Bunny %d took %d damage!", choice, dmg);
    }

    if (bunnies[0].hp <= 0 && bunnies[1].hp <= 0 && bunnies[2].hp <= 0) {
      puts("r2uwu2 wins!");
      fflush(stdout);
      return 0;
    } else if (hp < 0) {
      puts("the resort wins...");
      fflush(stdout);
      return 1;
    }
  }
}
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `dicegang/dicectf-quals-2025-challenges`
- Path: `pwn/r2uwu2s-resort/resort.c`
- Commit: `0dc2f550a9c7666f11c4fa85efb313292dd518df`
- URL: https://github.com/dicegang/dicectf-quals-2025-challenges/blob/0dc2f550a9c7666f11c4fa85efb313292dd518df/pwn/r2uwu2s-resort/resort.c

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
