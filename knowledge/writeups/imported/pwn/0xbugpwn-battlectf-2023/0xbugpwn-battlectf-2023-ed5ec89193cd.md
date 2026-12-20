# minon

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-D3B05A8C09B5A75F`
> Repository: 0xbugpwn/battleCTF-2023
> Original path: Prequal/Pwn/Danxome/public/minon.c
> Source: https://github.com/0xbugpwn/battleCTF-2023/blob/9d70fd903f14ab4a32e3cf4852dc5638cfb2d164/Prequal/Pwn/Danxome/public/minon.c
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `general`
**Platform:** BattleCTF 2023
**Difficulty:** 

## Description

include  include  include  define MINON_SIZE 10 define MAX_NAME_SIZE 0x40

## Concept

include  include  include  define MINON_SIZE 10 define MAX_NAME_SIZE 0x40

## Objective

Use the documented minon script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- minon
- binary_exploitation

## Phases

### analysis: Review the documented script

include  include  include  define MINON_SIZE 10 define MAX_NAME_SIZE 0x40

**Expected:** The script's inputs and assumptions match the target.

### exploitation: minon

Run the documented minon script with challenge-specific values.

```c
#include 
#include 
#include 

#define MINON_SIZE 10
#define MAX_NAME_SIZE 0x40

typedef struct Awhouangan Awhouangan;
typedef struct Gbeto Gbeto;
typedef struct Minon Minon;
typedef void (*speakFunc)(char*);

enum MinonType {
    AWHOUANGAN,
    GBETO
};

struct Minon
{
    speakFunc speak;
    enum MinonType type;
    char* name;
};

struct Danxome
{
    int numOfMinon;
    Minon* minons[MINON_SIZE];
} danxome = { .numOfMinon = 0 };

void Nawi() {
    system("/bin/sh");
}

void print(char* str) {
    system("/usr/bin/date +\"%Y/%m/%d %H:%M.%S\" | tr -d '\n'");
    printf(": %s\n", str);
}

void speak(char* name) {
    print(name);
}

void init() {
  setvbuf(stdin, 0, 2, 0);
  setvbuf(stdout, 0, 2, 0);
  setvbuf(stderr, 0, 2, 0);
  alarm(60);
}

int menu() {
    int choice = -1;
    print("Welcome to Danxome Military zone !!!");
    print("1) Add Minon");
    print("2) Remove Minon");
    print("3) Report Minon Name");
    print("0) Exit");
    
    while (1) {
        printf("> ");
        scanf("%d", &choice);
        if (choice >= 0 && choice = MINON_SIZE) {
        print("[ERROR] The Military zone is full.");
        return;
    }

    for (idx = 0; idx  ");
        scanf("%d", &choice);
        if (choice == 1) {
            minon->type = AWHOUANGAN;
            break;
        } 
        if (choice == 2) {
            minon->type = GBETO;
            break;
        }
        printf("??\n");
    }

    minon->speak = speak;
    print("How long is the name? (max: 64 characters)");   
    while (1) {
        printf("> ");
        scanf("%d", &size);
        if (size >= 0 && size name = (char*) malloc(size);
            break;
        } 
        printf("??\n");
    }

    print("Name of minon?");
    printf("> ");
    read(0, minon->name, size);

    danxome.minons[idx] = minon;
    printf("> [DEBUG] Minon is added to Military zone %d\n", idx);
    danxome.numOfMinon++;
}

void remove_minon() {
    int choice;

    if (danxome.numOfMinon  ");
        scanf("%d", &choice);
        if (choice >= 0 && choice name);
    free(danxome.minons[choice]);

    printf("> [DEBUG] Minon is removed from zone %d\n", choice);
    
    danxome.numOfMinon--;
}

void report_name() {
    int choice;

    if (danxome.numOfMinon  ");
        scanf("%d", &choice);
        if (choice >= 0 && choice speak(danxome.minons[choice]->name);
}

int main(int argc, char const *argv[]) {
    int leave = 0;
    init();
    while(!leave) {
        switch (menu()) {
        case 1:
            add_minon();
            break;
        case 2:
            remove_minon();
            break;
        case 3:
            report_name();
            break;
        default:
            leave = 1;
        }
        printf("\n");
    }
    return 0;
}
```

**Expected:** The script produces the documented output or exploit result.

### analysis: Review the documented script

include  include  include  define MINON_SIZE 10

**Expected:** The script's inputs and assumptions match the target.

### exploitation: minon

Run the documented minon script with challenge-specific values.

```c
#include 
#include 
#include 

#define MINON_SIZE 10
//#define MAX_NAME_SIZE 0x40

typedef struct Awhouangan Awhouangan;
typedef struct Gbeto Gbeto;
typedef struct Minon Minon;
typedef void (*speakFunc)(char*);

enum MinonType {
    AWHOUANGAN,
    GBETO
};

struct Minon
{
    speakFunc speak;
    enum MinonType type;
    char* name;
};

struct Danxome
{
    int numOfMinon;
    Minon* minons[MINON_SIZE];
} danxome = { .numOfMinon = 0 };

void print(char* str) {
    system("/usr/bin/date +\"%Y/%m/%d %H:%M.%S\" | tr -d '\n'");
    printf(": %s\n", str);
}

void speak(char* name) {
    print(name);
}

void init() {
  setvbuf(stdin, 0, 2, 0);
  setvbuf(stdout, 0, 2, 0);
  setvbuf(stderr, 0, 2, 0);
  alarm(60);
}

int menu() {
    int choice = -1;
    print("Welcome to Danxome Military zone !!!");
    print("1) Add Minon");
    print("2) Remove Minon");
    print("3) Report Minon Name");
    print("0) Exit");
    
    while (1) {
        printf("> ");
        scanf("%d", &choice);
        if (choice >= 0 && choice = MINON_SIZE) {
        print("[ERROR] The Military zone is full.");
        return;
    }

    for (idx = 0; idx  ");
        scanf("%d", &choice);
        if (choice == 1) {
            minon->type = AWHOUANGAN;
            break;
        } 
        if (choice == 2) {
            minon->type = GBETO;
            break;
        }
        printf("??\n");
    }

    minon->speak = speak;
    minon->name = (char*) malloc(0x18);

    print("Name of minon?");
    printf("> ");
    read(0, minon->name, 0x18);

    danxome.minons[idx] = minon;
    printf("> [DEBUG] Minon is added to Military zone %d\n", idx);
    danxome.numOfMinon++;
}

void remove_minon() {
    int choice;

    if (danxome.numOfMinon  ");
        scanf("%d", &choice);
        if (choice >= 0 && choice name);
    free(danxome.minons[choice]);

    printf("> [DEBUG] Minon is removed from zone %d\n", choice);
    
    danxome.numOfMinon--;
}

void report_name() {
    int choice;

    if (danxome.numOfMinon  ");
        scanf("%d", &choice);
        if (choice >= 0 && choice speak(danxome.minons[choice]->name);
}

int main(int argc, char const *argv[]) {
    int leave = 0;
    init();
    while(!leave) {
        switch (menu()) {
        case 1:
            add_minon();
            break;
        case 2:
            remove_minon();
            break;
        case 3:
            report_name();
            break;
        default:
            leave = 1;
        }
        printf("\n");
    }
    return 0;
}
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `0xbugpwn/battleCTF-2023`
- Path: `Prequal/Pwn/Danxome/public/minon.c`
- Commit: `9d70fd903f14ab4a32e3cf4852dc5638cfb2d164`
- URL: https://github.com/0xbugpwn/battleCTF-2023/blob/9d70fd903f14ab4a32e3cf4852dc5638cfb2d164/Prequal/Pwn/Danxome/public/minon.c
- Source: https://github.com/0xbugpwn/battleCTF-2023/blob/9d70fd903f14ab4a32e3cf4852dc5638cfb2d164/Prequal/Pwn/Danxome2/public/minon.c

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
