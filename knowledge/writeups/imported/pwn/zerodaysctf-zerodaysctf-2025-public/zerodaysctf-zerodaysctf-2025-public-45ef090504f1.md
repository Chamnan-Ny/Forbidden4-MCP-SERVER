# chall

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-0FDAB879BF4516A1`
> Repository: ZeroDaysCTF/ZeroDaysCTF_2025_Public
> Original path: Pwn/CompetitionTime/src/chall.c
> Source: https://github.com/ZeroDaysCTF/ZeroDaysCTF_2025_Public/blob/5cd356dda8f8fd43c467819821f199347cd6bb27/Pwn/CompetitionTime/src/chall.c
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `general`
**Platform:** ZeroDaysCTF 2025 Public
**Difficulty:** 

## Description

include  include  include  include  include  define MAX_WINS 100

## Concept

include  include  include  include  include  define MAX_WINS 100

## Objective

Use the documented chall script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- chall
- binary_exploitation

## Tools

file

## Phases

### analysis: Review the documented script

include  include  include  include  include  define MAX_WINS 100

**Expected:** The script's inputs and assumptions match the target.

### exploitation: chall

Run the documented chall script with challenge-specific values.

```c
#include 
#include 
#include 
#include 
#include 

#define MAX_WINS 100

__attribute__((constructor)) void setup() {
    setbuf(stdin, NULL);
    setbuf(stdout, NULL);
    setbuf(stderr, NULL);
}

int wins = 0;

void print_flag() {
    FILE *file_ptr;
    char ch;
    file_ptr = fopen("flag.txt", "r");

    if (NULL == file_ptr) {
        printf("Error opening flag, contact an admin \n");
          exit(0);
    }
    while ((ch = fgetc(file_ptr)) != EOF) {
        printf("%c", ch);
    }
    fclose(file_ptr);
}

int flipcoin() {
    time_t current_time = time(NULL);
    int k = 0x543344;
    unsigned int seed = current_time ^ k;
    srand(seed);
    return rand() % 2;1
}

void play_game() {
    char choice;
    int coin_flip;
    
    while (wins < MAX_WINS) {
        printf("Round %d - Predict Dougal's choice (heads/tails): ", wins + 1);
        scanf(" %c", &choice);
        
        int t_choice = (choice == 'h' || choice == 'H') ? 0 : 1;
        
        coin_flip = flipcoin();
        
        const char* result_str = (coin_flip == 0) ? "heads" : "tails";
        
        if (t_choice == coin_flip) {
            wins++;
            printf("Dougal: %s\n", result_str);
            printf("Dougal: \"Ah Ted, that's %d times in a row now! This is no fun anymore.\"\n", wins);
            printf("You have %d consecutive wins.\n\n", wins);
        } else {
            printf("Dougal: %s\n", result_str);
            printf("Dougal: \"Ha! I win this one, Ted! I'm going to be a great Elvis!\"\n");
            printf("Ted: \"That's just beginner's luck, Dougal.\"\n");
            printf("Game over after %d consecutive wins.\n\n", wins);
            exit(0);
        }
        sleep(1);
    }
    
    print_flag();
}

int main() {
    printf("'All Priests Look-Alike Competition'!\n\n");
    printf("You must predict what side Dougal wants 100 times in a row to win.\n");
    play_game();
    return 0;
}
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `ZeroDaysCTF/ZeroDaysCTF_2025_Public`
- Path: `Pwn/CompetitionTime/src/chall.c`
- Commit: `5cd356dda8f8fd43c467819821f199347cd6bb27`
- URL: https://github.com/ZeroDaysCTF/ZeroDaysCTF_2025_Public/blob/5cd356dda8f8fd43c467819821f199347cd6bb27/Pwn/CompetitionTime/src/chall.c

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
