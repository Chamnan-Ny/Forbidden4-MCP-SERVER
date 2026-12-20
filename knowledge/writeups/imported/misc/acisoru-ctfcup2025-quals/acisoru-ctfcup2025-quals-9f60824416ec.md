# dev

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-146406A64EEC5FA3`
> Repository: acisoru/ctfcup2025-quals
> Original path: tasks/beginners/babymisc/dev/main.c
> Source: https://github.com/acisoru/ctfcup2025-quals/blob/299f6cbd94b6f094eb4c8323d306c7478fdb799a/tasks/beginners/babymisc/dev/main.c
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Ctfcup 2025 Quals
**Difficulty:** 

## Description

include  include  include  include  define FLAG_COST 13371337

## Concept

include  include  include  include  define FLAG_COST 13371337

## Objective

Use the documented public script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- dev
- miscellaneous
- public

## Tools

file

## Phases

### analysis: Review the documented script

include  include  include  include  define FLAG_COST 13371337

**Expected:** The script's inputs and assumptions match the target.

### exploitation: dev

Run the documented dev script with challenge-specific values.

```c
#include 
#include 
#include 
#include 

#define FLAG_COST 13371337

void setup() {
    setvbuf(stdin, NULL, _IONBF, 0);
    setvbuf(stdout, NULL, _IONBF, 0);
    setvbuf(stderr, NULL, _IONBF, 0);
    alarm(60);

    FILE *fp = fopen("/dev/urandom", "r");
    unsigned int seed;
    fread(&seed, sizeof(unsigned int), 1, fp);
    srand(seed);
    fclose(fp);
};

int main() {
    setup();

    int money = 1000;
    int bets = 10;

    for (int i = 0; i  money) {
            puts("You don't have enough money to bet");
            continue;
        }
        
        money -= bet;

        printf("Enter your guess: ");
        int guess;
        scanf("%d", &guess);

        if (guess  100) {
            printf("Invalid guess\n");
            continue;
        }
        if (guess == rand() % 100) {
            printf("You won! You got %d money\n", bet * 2);
            money += bet * 2;
        } else {
            printf("You lost! You lost %d money\n", bet);
            money -= bet;
        }
        bets--;
    }

    if (money >= FLAG_COST) {
        puts("You have enough money to buy the flag");
        FILE *fp = fopen("flag.txt", "r");

        if (fp == NULL) {
            puts("Error: flag.txt not found");
            return 1;
        }
        char flag[100];
        fscanf(fp, "%s", flag);
        printf("Flag: %s\n", flag);
        fclose(fp);
    } else {
        puts("You don't have enough money to buy the flag");
    }
}
```

**Expected:** The script produces the documented output or exploit result.

### exploitation: public

Run the documented public script with challenge-specific values.

```c
#include 
#include 
#include 
#include 

#define FLAG_COST 13371337

void setup() {
    setvbuf(stdin, NULL, _IONBF, 0);
    setvbuf(stdout, NULL, _IONBF, 0);
    setvbuf(stderr, NULL, _IONBF, 0);
    alarm(60);

    FILE *fp = fopen("/dev/urandom", "r");
    unsigned int seed;
    fread(&seed, sizeof(unsigned int), 1, fp);
    srand(seed);
    fclose(fp);
};

int main() {
    setup();

    int money = 1000;
    int bets = 10;

    for (int i = 0; i  money) {
            puts("You don't have enough money to bet");
            continue;
        }
        
        money -= bet;

        printf("Enter your guess: ");
        int guess;
        scanf("%d", &guess);

        if (guess  100) {
            printf("Invalid guess\n");
            continue;
        }
        if (guess == rand() % 100) {
            printf("You won! You got %d money\n", bet * 2);
            money += bet * 2;
        } else {
            printf("You lost! You lost %d money\n", bet);
            money -= bet;
        }
        bets--;
    }

    if (money >= FLAG_COST) {
        puts("You have enough money to buy the flag");
        FILE *fp = fopen("flag.txt", "r");

        if (fp == NULL) {
            puts("Error: flag.txt not found");
            return 1;
        }
        char flag[100];
        fscanf(fp, "%s", flag);
        printf("Flag: %s\n", flag);
        fclose(fp);
    } else {
        puts("You don't have enough money to buy the flag");
    }
}
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `acisoru/ctfcup2025-quals`
- Path: `tasks/beginners/babymisc/dev/main.c`
- Commit: `299f6cbd94b6f094eb4c8323d306c7478fdb799a`
- URL: https://github.com/acisoru/ctfcup2025-quals/blob/299f6cbd94b6f094eb4c8323d306c7478fdb799a/tasks/beginners/babymisc/dev/main.c
- Source: https://github.com/acisoru/ctfcup2025-quals/blob/299f6cbd94b6f094eb4c8323d306c7478fdb799a/tasks/beginners/babymisc/public/main.c

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
