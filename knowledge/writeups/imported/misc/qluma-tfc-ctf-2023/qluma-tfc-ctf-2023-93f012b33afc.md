# pwngate

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-832210E94313C668`
> Repository: qLuma/TFC-CTF-2023
> Original path: Pwn;Gate/pwngate.c
> Source: https://github.com/qLuma/TFC-CTF-2023/blob/6a94fe275eea004246939d7a04cd2184eda1df15/Pwn;Gate/pwngate.c
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** TFC CTF 2023
**Difficulty:** 

## Description

include  include  include  include  include

## Concept

include  include  include  include  include

## Objective

Use the documented pwngate script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- pwngate
- miscellaneous

## Phases

### analysis: Review the documented script

include  include  include  include  include

**Expected:** The script's inputs and assumptions match the target.

### exploitation: pwngate

Run the documented pwngate script with challenge-specific values.

```c
#include 
#include 
#include 
#include 
#include 

void win(){
    system("/bin/sh");
}

struct leveling{
    int sane;
    int armed;
    char password[12];
    long int memory;
    char memories[40];
}leveling;

void sanity(){
    puts("\nI don't recognize you, answer some questions first.");
    sleep(1);
    int score = 0;
    int played = 0;
    char answers[4][50];
    while(1){
        puts("------------------------------");
        puts("[1] Answer my questions");
        puts("[2] Show your answers");
        puts("[3] See your score");
        puts("[4] Return");
        puts("------------------------------");
        printf("Choose: ");

        char choice[5] = {0};
        unsigned int number;
        fgets(choice, 5, stdin);
        number = atoi(choice);

        if (number == 1){
            for (int i=0; i  8)
            break;
    }

}

void timeleap(){
    puts("You've pressed the button... be ready for the leap!");
    sleep(0.25);
    timeline.leap();
}
void fate(){
    puts("You did not break the 1% barrier...\nYour fate did not change.");
}

void new_fate(){
    puts("You've chosen another fate....");
    whereami();
}

void current_leap(){
    timeline.leap = fate;
    leveling.sane = 0;
    leveling.memory = 0;
    password();
    leveling.armed = 0;
}

void menu(){
    printf("Enter your name: ");
    fgets(timeline.name, 15, stdin);
    while(69 == 69){
        puts("\nWhat are you going to do?");
        puts("-------------------------");
        puts("[1] Try to change the timeline");
        puts("[2] Time leap");
        puts("[3] Ensure your sanity");
        puts("[4] Remember who you are");
        puts("[5] Exit");
        puts("-------------------------");
        printf("Enter choice: ");

        char choice[5] = {0};
        unsigned int number;
        fgets(choice, 5, stdin);
        number = atoi(choice);

        if (number == 1)
            divergence_meter();
        else if (number == 2)
            timeleap();
        else if (number == 3){
            if (leveling.sane != 0)
                sanity();
            else
                puts("You are sane.");
        }
        else if (number == 5)
            exit(0);
        else if (number == 4){
             if (leveling.armed != 0)
                okabe();
            else
                puts("You didn't play the game yet! :(");   
        }
        else
            puts("Try again.\n");
    }
    
}

int main(){
    printf("Your current timeline is horrible.\n");
    sleep(1);
    printf("In order to reach the Pwn;Gate you are ready to sacrifice everything...\n\n");
    sleep(1);
    setup();
    current_leap();
    menu();
}
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `qLuma/TFC-CTF-2023`
- Path: `Pwn;Gate/pwngate.c`
- Commit: `6a94fe275eea004246939d7a04cd2184eda1df15`
- URL: https://github.com/qLuma/TFC-CTF-2023/blob/6a94fe275eea004246939d7a04cd2184eda1df15/Pwn;Gate/pwngate.c

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
