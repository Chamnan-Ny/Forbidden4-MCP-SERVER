# vm

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-C2843529E2A0C37D`
> Repository: TowerofHanoi/ToH-CTF-2025-Challenges
> Original path: pwn/pwn-milk-processor/src/vm.c
> Source: https://github.com/TowerofHanoi/ToH-CTF-2025-Challenges/blob/c1e728b67ba618447b38bc69a53f81cfa64cd274/pwn/pwn-milk-processor/src/vm.c
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `general`
**Platform:** ToH CTF 2025 Challenges
**Difficulty:** 

## Description

include  include  include  include  include  include  define MAX_PROGRAM_SIZE 4096 define MAX_STACK_SIZE 256 define NUM_REGISTERS 8

## Concept

include  include  include  include  include  include  define MAX_PROGRAM_SIZE 4096 define MAX_STACK_SIZE 256 define NUM_REGISTERS 8

## Objective

Use the documented vm script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- vm
- binary_exploitation

## Phases

### analysis: Review the documented script

include  include  include  include  include  include  define MAX_PROGRAM_SIZE 4096 define MAX_STACK_SIZE 256 define NUM_REGISTERS 8

**Expected:** The script's inputs and assumptions match the target.

### exploitation: vm

Run the documented vm script with challenge-specific values.

```c
#include 
#include 
#include 
#include 
#include 
#include 

#define MAX_PROGRAM_SIZE 4096 
#define MAX_STACK_SIZE 256    
#define NUM_REGISTERS 8

typedef enum {
    // Control Flow
    OP_NOP  = 0x00,
    OP_JMP  = 0x01,
    OP_JE   = 0x02,
    OP_JNE  = 0x03, 
    OP_CALL = 0x04, 
    OP_RET  = 0x05, 

    // Data Movement
    OP_MOV_REG_IMM = 0x10,
    OP_MOV_REG_REG = 0x11,

    // Stack Operations
    OP_PUSH_IMM = 0x20, 
    OP_PUSH_REG = 0x21, 
    OP_POP_REG  = 0x22, 

    // Arithmetic
    OP_ADD_REG_IMM = 0x30,
    OP_ADD_REG_REG = 0x31,
    OP_SUB_REG_IMM = 0x32,
    OP_SUB_REG_REG = 0x33,
    
    // Logical
    OP_XOR_REG_IMM = 0x40,
    OP_XOR_REG_REG = 0x41,

    // Comparison
    OP_CMP_REG_IMM = 0x50,
    OP_CMP_REG_REG = 0x51,  

    // System
    OP_HALT = 0xFF 
} Opcode;

typedef struct {
    unsigned char instructions[MAX_PROGRAM_SIZE];
    int32_t stack[MAX_STACK_SIZE];

    int32_t sp; 
    int32_t ip; 
    
    int32_t regs[NUM_REGISTERS];

    bool zf;

    bool running;
} VM;
VM vm;

void banner();
void run_vm();
int32_t fetch_imm32();
uint8_t fetch_reg_idx();

void banner() {
    puts("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~");
    puts("        Welcome to the Milk Processor™       ");
    puts("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~");
    puts("Give me your best MILK byte-code.");
}

void run_vm() {
    vm.running = true;
    while (vm.running && vm.ip = MAX_STACK_SIZE) {
                    vm.running = false;
                    break;
                }
                vm.stack[vm.sp++] = vm.ip; 
                vm.ip = imm_val; 
                break;
            case OP_RET:
                if (vm.sp = MAX_STACK_SIZE) {
                    vm.running = false;
                    break;
                }
                vm.stack[vm.sp++] = imm_val;
                break;
            case OP_PUSH_REG:
                r1_idx = fetch_reg_idx();
                if (vm.sp > MAX_STACK_SIZE) {
                    vm.running = false;
                    break;
                }
                vm.stack[vm.sp++] = vm.regs[r1_idx];
                break;
            case OP_POP_REG:
                r1_idx = fetch_reg_idx();
                if (vm.sp = NUM_REGISTERS) {
        fprintf(stdout, "[ERROR] Invalid register index %d at IP=0x%x\n", idx, vm.ip - 1);
        vm.running = false;
        return 0;
    }
    return idx;
}

void ignore_buffering() {
    setvbuf(stdout, NULL, _IONBF, 0); 
    setvbuf(stderr, NULL, _IONBF, 0); 
    setvbuf(stdin, NULL, _IONBF, 0);  
}

int main() {
    ignore_buffering(); 
    banner();
    memset(&vm, 0, sizeof(VM));
    printf("> ");
    if (fread(vm.instructions, 1, MAX_PROGRAM_SIZE, stdin) <= 0) {
        fprintf(stdout, "[ERROR] Failed to read instructions from stdin.\n");
        return 1;
    }
    run_vm();
    return 0;
}
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `TowerofHanoi/ToH-CTF-2025-Challenges`
- Path: `pwn/pwn-milk-processor/src/vm.c`
- Commit: `c1e728b67ba618447b38bc69a53f81cfa64cd274`
- URL: https://github.com/TowerofHanoi/ToH-CTF-2025-Challenges/blob/c1e728b67ba618447b38bc69a53f81cfa64cd274/pwn/pwn-milk-processor/src/vm.c

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
