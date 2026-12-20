# locked in

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-0D9DEB60CA6ECA49`
> Repository: dicegang/dicectf-quals-2026-challenges
> Original path: rev/locked-in/locked_in.c
> Source: https://github.com/dicegang/dicectf-quals-2026-challenges/blob/308891d205d5d16329b0c0e888f430f73b35d54b/rev/locked-in/locked_in.c
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `binary_patching`
**Platform:** Dicectf Quals 2026 Challenges
**Difficulty:** 

## Description

include  include  include  include  include  include  include  include  include  include "types.h" define DEBUG_PRINT 0 define MEMORY_SIZE 4096 define unreachable() __builtin_unreachable()

## Concept

include  include  include  include  include  include  include  include  include  include "types.h" define DEBUG_PRINT 0 define MEMORY_SIZE 4096 define unreachable() __builtin_unreachable()

## Objective

Use the documented locked in script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- locked in
- reverse_engineering

## Tools

file

## Phases

### analysis: Review the documented script

include  include  include  include  include  include  include  include  include  include "types.h" define DEBUG_PRINT 0 define MEMORY_SIZE 4096 define unreachable() __builtin_unreachable()

**Expected:** The script's inputs and assumptions match the target.

### exploitation: locked in

Run the documented locked in script with challenge-specific values.

```c
#include 
#include 
#include 
#include 
#include 
#include 
#include 
#include 
#include 

#include "types.h"

#define DEBUG_PRINT 0

#define MEMORY_SIZE 4096

#define unreachable() __builtin_unreachable()

typedef enum : s64 {
    LOCK, UNLOCK, WAIT, WAKE, SPAWN, HALT, // halts the current thread
    PUSH_CONST, POP, DUP, DUP2, DUP_X1, SWAP, NOP, // nan mais frérot c'est classique
    INC, DEC, CLEAR,
    ADD, SUB, MUL, DIV,
    AND, OR, XOR, NOT,
    BZ, BNZ, CALL, RET, // bz, bnz, call has an operand
    READ, WRITE,
    LOAD, STORE
} insn_t;

static bool is_branch_insn(insn_t insn) {
    return insn == BZ || insn == BNZ;
}

static bool has_data(insn_t insn) {
    // PUSH_CONST, branch instructions, and CALL have data
    return insn == PUSH_CONST || insn == CALL || is_branch_insn(insn);
}

static int is_legal_insn(s64 n) {
    return n >= LOCK && n = 0) || !(program_count = 0) || !(address capacity = 1024;
    ds->size = 0;
    ds->stack = (s64 *) calloc(ds->capacity, sizeof(s64));
    if (!ds->stack) {
        printf("Failed to allocate required data\n");
        exit(EXIT_FAILURE);
    }
}

void free_data_stack(data_stack_t *ds) {
    free(ds->stack);
    ds->stack = NULL;
    ds->size = 0;
    ds->capacity = 0;
}

static void push(data_stack_t *ds, s64 value) {
    if (ds->size >= ds->capacity) {
        printf("Data stack overflow\n");
        exit(EXIT_FAILURE);
    }
    ds->stack[ds->size++] = value;
}

static s64 pop(data_stack_t *ds) {
    if (ds->size == 0) {
        printf("Data stack underflow\n");
        exit(EXIT_FAILURE);
    }
    return ds->stack[--ds->size];
}

bool interpret_vm_blocking(data_stack_t *data_stack, s64 pc); // returns whether the program is halted; otherwise, just method return
void *interpret_vm_entry(void *arg); // run this and then exit (if main thread)

int main(int argc, char *argv[]) {
    setvbuf(stdin, NULL, _IONBF, 0);
    setvbuf(stdout, NULL, _IONBF, 0);

    if (argc size);
        // print top 10 stack values
        size_t start = data_stack->size >= 10 ? data_stack->size - 10 : 0;
        for (size_t i=start; isize; i++) {
            printf("  [%zu]: %zd\n", i, data_stack->stack[i]);
        }
#endif
        assert_valid_program_count(pc);
        bytecode_t bytecode = vm_state.bytecode_buffer[pc];
        if (bytecode.insn == HALT) {
            return true; // forcefully halted
        } else if (bytecode.insn == RET) {
            return false; // not forcefully halted
        } else if (bytecode.insn == CALL) {
            s64 call_address = bytecode.data;
            bool halted = interpret_vm_blocking(data_stack, call_address);
            if (halted) return true; // propagate halt
            pc++;
            continue;
        } else if (is_branch_insn(bytecode.insn)) {
            // Handle branch instructions
            s64 branch_data = pop(data_stack);
            bool b_condition;
            if (bytecode.insn == BZ) {
                b_condition = branch_data == 0;
            } else if (bytecode.insn == BNZ) {
                b_condition = branch_data != 0;
            } else {
                unreachable();
            }

            if (b_condition) {
                s64 branch_offset = bytecode.data;
                pc += branch_offset;
            } else {
                pc++; // skip the branch instruction
            }
            continue;
        } else if (bytecode.insn == PUSH_CONST) {
            push(data_stack, bytecode.data);
            pc++;
        } else if (bytecode.insn == POP) {
            (void)pop(data_stack);
            pc++;
            continue;
        } else if (bytecode.insn == DUP) {
            if (data_stack->size == 0) {
                printf("Stack underflow\n");
                exit(EXIT_FAILURE);
            }

            if (data_stack->size >= data_stack->capacity) {
                printf("Stack overflow\n");
                exit(EXIT_FAILURE);
            }

            data_stack->stack[data_stack->size] = data_stack->stack[data_stack->size - 1];
            data_stack->size++;
            pc++;
            continue;
        } else if (bytecode.insn == DUP2) {
            if (data_stack->size size + 1 >= data_stack->capacity) {
                printf("Stack overflow\n");
                exit(EXIT_FAILURE);
            }

            data_stack->stack[data_stack->size] = data_stack->stack[data_stack->size - 2];
            data_stack->stack[data_stack->size + 1] = data_stack->stack[data_stack->size - 1];
            data_stack->size += 2;
            pc++;
            continue;
        } else if (bytecode.insn == DUP_X1) { // b a -> a b a
            if (data_stack->size size >= data_stack->capacity) {
                printf("Stack overflow\n");
                exit(EXIT_FAILURE);
            }

            s64 top = data_stack->stack[data_stack->size - 1];
            memmove(&data_stack->stack[data_stack->size - 1], &data_stack->stack[data_stack->size - 2], sizeof(s64) * 2);
            data_stack->stack[data_stack->size - 2] = top;
            data_stack->size++;
            pc++;
            continue;
        } else if (bytecode.insn == SWAP) { // a b -> b a
            if (data_stack->size stack[data_stack->size - 1];
            data_stack->stack[data_stack->size - 1] = data_stack->stack[data_stack->size - 2];
            data_stack->stack[data_stack->size - 2] = temp;
            pc++;
            continue;
        } else if (bytecode.insn == NOP) {
            pc++;
            continue;
        } else if (
            bytecode.insn == ADD || bytecode.insn == SUB || bytecode.insn == MUL ||
            bytecode.insn == DIV || bytecode.insn == AND || bytecode.insn == OR ||
            bytecode.insn == XOR
        ) {
            // binary operators a b -> result
            s64 b = pop(data_stack);
            s64 a = pop(data_stack);

            s64 result;
            switch (bytecode.insn) {
                case ADD:
                    result = a + b;
                    break;
                case SUB:
                    result = a - b;
                    break;
                case MUL:
                    result = a * b;
                    break;
                case DIV:
                    result = a / b;
                    break;
                case AND:
                    result = a & b;
                    break;
                case OR:
                    result = a | b;
                    break;
                case XOR:
                    result = a ^ b;
                    break;
                default:
                    unreachable();
            }

            push(data_stack, result);
            pc++;
            continue;
        } else if (
            bytecode.insn == INC || bytecode.insn == DEC || bytecode.insn == CLEAR ||
            bytecode.insn == NOT
        ) {
            // unary operators a -> result
            s64 value = pop(data_stack);
            
            s64 result;
            switch (bytecode.insn) {
                case INC:
                    result = value + 1;
                    break;
                case DEC:
                    result = value - 1;
                    break;
                case CLEAR:
                    result = 0;
                    break;
                case NOT:
                    result = ~value;
                    break;
                default:
                    unreachable();
            }
            push(data_stack, result);
            pc++;
            continue;
        } else if (bytecode.insn == LOAD) {
            // address -> value
            s64 address_value = pop(data_stack);
            assert_valid_memory_address(address_value);
            s64 loaded = __atomic_load_n(&vm_state.memory[(size_t)address_value].as_s64, __ATOMIC_SEQ_CST);
            push(data_stack, loaded);
            pc++;
            continue;
        } else if (bytecode.insn == STORE) {
            // value address
            s64 address_value = pop(data_stack);
            s64 store_val = pop(data_stack);
            assert_valid_memory_address(address_value);
            __atomic_store_n(&vm_state.memory[(size_t)address_value].as_s64, store_val, __ATOMIC_SEQ_CST);
            pc++;
            continue;
        } else if (bytecode.insn == READ) {
            // read a char value from stdin
            int c = getchar();
            push(data_stack, (s64)c);
            pc++;
            continue;
        } else if (bytecode.insn == WRITE) {
            // write a char value to stdout
            s64 value = pop(data_stack);
            putchar((char)(value & 0xFF));
            pc++;
            continue;
        } else if (bytecode.insn == LOCK) {
            // do a futex syscall for lock on the memory address
            s64 lock_address = pop(data_stack);
            assert_valid_memory_address(lock_address);
            u32 *addr = &vm_state.memory[(size_t)lock_address].as_u32;
            // make FUTEX_LOCK_PI syscall
            int result = syscall(SYS_futex, addr, FUTEX_LOCK_PI, 0, NULL, NULL, 0);
            if (result == -1) {
                result = errno; // return errno on failure
            }
            push(data_stack, (s64)result);
            pc++;
            continue;
        } else if (bytecode.insn == UNLOCK) {
            // do a futex syscall for unlock on the memory address
            s64 unlock_address = pop(data_stack);
            assert_valid_memory_address(unlock_address);
            u32 *addr = &vm_state.memory[(size_t)unlock_address].as_u32;
            // make FUTEX_UNLOCK_PI syscall
            int result = syscall(SYS_futex, addr, FUTEX_UNLOCK_PI, 0, NULL, NULL, 0);
            if (result == -1) {
                result = errno; // return errno on failure
            }
            push(data_stack, (s64)result);
            pc++;
            continue;
        } else if (bytecode.insn == WAIT) {
            // do a futex syscall for wait on the memory address
            s64 wait_address = pop(data_stack);
            s64 expected_value = pop(data_stack);
            assert_valid_memory_address(wait_address);
            u32 *addr = &vm_state.memory[(size_t)wait_address].as_u32;
            // make FUTEX_WAIT syscall
            int result = syscall(SYS_futex, addr, FUTEX_WAIT, expected_value, NULL, NULL, 0);
            if (result == -1) {
                result = errno; // return errno on failure
            }
            push(data_stack, (s64)result);
            pc++;
            continue;
        } else if (bytecode.insn == WAKE) {
            // do a futex syscall for wake on the memory address
            s64 wake_address = pop(data_stack);
            s64 num_wake = pop(data_stack);
            assert_valid_memory_address(wake_address);
            u32 *addr = &vm_state.memory[(size_t)wake_address].as_u32;
            // make FUTEX_WAKE syscall
            int result = syscall(SYS_futex, addr, FUTEX_WAKE, num_wake, NULL, NULL, 0);
            if (result == -1) {
                result = errno; // return errno on failure
            }
            push(data_stack, (s64)result);
            pc++;
            continue;
        } else if (bytecode.insn == SPAWN) {
            // spawn a new interpreter thread
            // pthread create
            // to call interpret_vm_entry
#if DEBUG_PRINT
            printf("Spawning new thread...\n");
#endif
            pthread_t thread;
            int err = pthread_create(&thread, NULL, &interpret_vm_entry, NULL);
            if (err != 0) {
                printf("Failed to create thread\n");
                exit(EXIT_FAILURE);
            }
            // detach the thread
            pthread_detach(thread);
            pc++;
            continue;
        } else {
            printf("Unknown instruction: %ld\n", bytecode.insn);
            exit(EXIT_FAILURE);
        } // todo: implement first row instructions (lock, unlock, spawn)
    }
    unreachable();
}
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `dicegang/dicectf-quals-2026-challenges`
- Path: `rev/locked-in/locked_in.c`
- Commit: `308891d205d5d16329b0c0e888f430f73b35d54b`
- URL: https://github.com/dicegang/dicectf-quals-2026-challenges/blob/308891d205d5d16329b0c0e888f430f73b35d54b/rev/locked-in/locked_in.c

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
