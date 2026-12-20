# chall

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-A65058A2BD9E12EE`
> Repository: TJCSec/tjctf-2025-challenges
> Original path: pwn/linked/bin/chall.c
> Source: https://github.com/TJCSec/tjctf-2025-challenges/blob/1dac2f95c76973c01d6931753334cbc63e2aeaef/pwn/linked/bin/chall.c
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `general`
**Platform:** Tjctf 2025 Challenges
**Difficulty:** 

## Description

include  include  include  include  include  include

## Concept

include  include  include  include  include  include

## Objective

Use the documented chall script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- chall
- binary_exploitation

## Phases

### analysis: Review the documented script

include  include  include  include  include  include

**Expected:** The script's inputs and assumptions match the target.

### exploitation: chall

Run the documented chall script with challenge-specific values.

```c
#include 
#include 
#include 
#include 
#include 
#include 

struct event {
    int time;
    char name[128];
    struct event *next;
};

struct eventList {
    int size;
    struct event *head;
};

void displayEvents(struct eventList *events) {
    puts("Calendar events:");

    struct event *cur = events->head;
    for (int i = 0; i size; i++) {
        if (cur->time == 0) {
            break;
        }
        printf("%u:00 - %s\n", cur->time, cur->name);
        cur = cur->next;
    }
    printf("\n\n");
}

void inpcpy(char *dst, char *src) {
    int ind = 0;
    while (src[ind] != '\n') {
        dst[ind] = src[ind];
        ind++;
    }
}

int main() {
    char inputBuffer[256] = {'\0'};
    struct eventList events;
    events.head = malloc(sizeof(struct event));
    events.head->next = NULL;
    events.head->time = 0;
    events.size = 1;

    setbuf(stdout, NULL);

    for (int i = 0; i next != NULL) {
            cur = cur->next;
        }
        cur->next = malloc(sizeof(struct event));
        cur->next->next = NULL;
        cur->next->time = 0;
        events.size++;

        printf("Event time? (1-24) ");
        fgets(inputBuffer, sizeof(inputBuffer), stdin);
        int t = atoi(inputBuffer);
        if (t == 0) {
            free(cur->next);
            cur->next = NULL;
            events.size--;
            printf("Invalid integer: %s\n", inputBuffer);
            continue;
        }
        cur->time = t;

        printf("Event name? ");
        fgets(inputBuffer, sizeof(inputBuffer), stdin);
        inpcpy(cur->name, inputBuffer);

        displayEvents(&events);
    }
    
    puts("2 events and still couldn't get the flag?");
    puts("smhmh");
    puts("just run like...");
    puts("cat flag.txt");
    puts("or something like that");
    return 0;
}
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `TJCSec/tjctf-2025-challenges`
- Path: `pwn/linked/bin/chall.c`
- Commit: `1dac2f95c76973c01d6931753334cbc63e2aeaef`
- URL: https://github.com/TJCSec/tjctf-2025-challenges/blob/1dac2f95c76973c01d6931753334cbc63e2aeaef/pwn/linked/bin/chall.c

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
