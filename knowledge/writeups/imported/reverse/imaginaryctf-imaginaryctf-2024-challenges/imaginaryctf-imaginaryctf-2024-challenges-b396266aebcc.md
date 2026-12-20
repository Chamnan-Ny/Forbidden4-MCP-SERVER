# svm revenge

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-E993C27A984C089A`
> Repository: ImaginaryCTF/ImaginaryCTF-2024-Challenges
> Original path: Reversing/svm_revenge/challenge/svm_revenge.c
> Source: https://github.com/ImaginaryCTF/ImaginaryCTF-2024-Challenges/blob/21ea0e040638b953f5cc0efca1d900024899a7bc/Reversing/svm_revenge/challenge/svm_revenge.c
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** ImaginaryCTF 2024 Challenges
**Difficulty:** 

## Description

include  include  include  include  include "program.h"

## Concept

include  include  include  include  include "program.h"

## Objective

Use the documented svm revenge script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- svm revenge
- reverse_engineering
- Node.js

## Tools

file

## Phases

### analysis: Review the documented script

include  include  include  include  include "program.h"

**Expected:** The script's inputs and assumptions match the target.

### exploitation: svm revenge

Run the documented svm revenge script with challenge-specific values.

```c
#include 
#include 
#include 
#include 

typedef enum {
    HALT,
    MUL,
    PUSH,
    ADD,
    POP,
    PUSH_IMM,
    // TRAP
} Opcode;

#include "program.h"

typedef struct Node {
    uint8_t value;
    struct Node* next;
} Node;

typedef struct {
    Node* head;
    Node* last;
    // int length;
} Queue;

typedef struct {
    uint8_t registers[33];
    Queue queue;
} State;

void push(Queue* queue, uint8_t value) {
    Node* last = (Node*)malloc(sizeof(Node));
    last->value = value;
    last->next = NULL;
    if(queue->last != NULL) {
        queue->last->next = last;
    } else {
        queue->head = last;
    }
    queue->last = last;
    // printf("Pushed, new length: %d\n", ++queue->length);
}

int pop(Queue* queue) {
    Node* head = queue->head;
    // if(head == NULL) {
    //     exit(1);
    // }
    int value = head->value;
    queue->head = head->next;
    if(queue->head == NULL) {
        queue->last = NULL;
    }
    free(head);
    // printf("Popped, new length: %d\n", --queue->length);
    return value;
}

void perform_operation(State* state, Opcode opcode, uint8_t argument) {
    int tmp;
    int tmp2;

    // printf("%d\n", opcode);

    switch(opcode) {
        case PUSH:
            push(&state->queue, state->registers[argument]);
            break;
        case PUSH_IMM:
            push(&state->queue, argument);
            break;
        case POP:
            tmp = pop(&state->queue);
            state->registers[argument] = tmp;
            break;
        case ADD:
            tmp = pop(&state->queue);
            tmp2 = pop(&state->queue);
            push(&state->queue, tmp + tmp2);
            break;
        case MUL:
            tmp = pop(&state->queue);
            tmp2 = pop(&state->queue);
            push(&state->queue, tmp * tmp2);
            break;
        // case TRAP:
        //     printf("TRAP %d reached\n", argument);
        //     break;
        // default:
        //     printf("Unknown opcode %d!\n", opcode);
        //     exit(2);
        //     break;
    }
}

void run_program(State* state, uint8_t* program) {
    int pc = 0;

    while(1) {
        Opcode opcode = (Opcode)program[pc++];
        uint8_t argument = program[pc++];

        if(opcode == HALT) {
            break;
        }

        perform_operation(state, opcode, argument);
    }
}

void process_chunk(const char* source, uint8_t* dest) {
    State state = { {}, { NULL, NULL } };

    for(int i = 0; i  0) {
        //     puts("TRAP");
        // }
        process_chunk(flag + i, dest + i);
    }

    fptr = fopen("output.bin", "w");
    fwrite(dest, 1, 64, fptr);
    fclose(fptr);

    free(dest);

    return 0;
}
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `ImaginaryCTF/ImaginaryCTF-2024-Challenges`
- Path: `Reversing/svm_revenge/challenge/svm_revenge.c`
- Commit: `21ea0e040638b953f5cc0efca1d900024899a7bc`
- URL: https://github.com/ImaginaryCTF/ImaginaryCTF-2024-Challenges/blob/21ea0e040638b953f5cc0efca1d900024899a7bc/Reversing/svm_revenge/challenge/svm_revenge.c

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
