# vm

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-C4539252785E9B0E`
> Repository: Nautilus-Institute/finals-2022
> Original path: corewar-ni/vm/vm.c
> Source: https://github.com/Nautilus-Institute/finals-2022/blob/105a488841f4a22d3eef023622a3e2521923569d/corewar-ni/vm/vm.c
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Finals 2022
**Difficulty:** 

## Description

include  include  include  include  include  include  include  include  include  include "vm.h" include "cpu.h" include "vis.h"

## Concept

include  include  include  include  include  include  include  include  include  include "vm.h" include "cpu.h" include "vis.h"

## Objective

Use the documented vm script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- vm
- miscellaneous

## Tools

file

## Phases

### analysis: Review the documented script

include  include  include  include  include  include  include  include  include  include "vm.h" include "cpu.h" include "vis.h"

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
#include 
#include 
#include 

#include "vm.h"
#include "cpu.h"
#include "vis.h"

void create_process(VM* vm, PROCESS* processes, PROCESS* parent, uint32_t new_location);

typedef struct area_t {
    size_t start;
    size_t end;
} area;

int load_program(VM* vm, int total_player, int player_id, uint8_t* program, size_t program_size,
        size_t random_offset, area* player_area)
{
    if (program_size > MAX_PROGRAM_SIZE * sizeof(INSTR)) {
        fprintf(stderr, "The program for player %d is too large!\n", player_id);
        return -1;
    }
    // Calculate start position
    int start_pos = (CORE_SIZE / total_player) * player_id;
    // the area between the current start pos and next start pos belongs to this player
    int next_start_pos = (CORE_SIZE / total_player) * (player_id + 1);
    player_area->start = start_pos;
    player_area->end = next_start_pos;
    if (player_id != 0) {
        start_pos += random_offset % (CORE_SIZE / total_player);
        start_pos %= CORE_SIZE;
    }
    memcpy(vm->arena + start_pos, program, program_size);
    return start_pos;
}

int execute_instruction(VM* vm, PROCESS* processes, PROCESS* proc)
{
    uint32_t pc = proc->registers[REG_PC];
    INSTR* instr = &vm->arena[pc];
    switch (instr->opcode) {
        case DAT:
            // Process dies
#ifdef DEBUG
            fprintf(stderr, "[%d:%d] %06x: DAT\n", proc->player->player_id, proc->proc_id, proc->registers[REG_PC]);
#endif
            proc->state = DEAD;
            break;
        case MOV:
#ifdef DEBUG
            fprintf(stderr, "[%d:%d] %06x: MOV\n", proc->player->player_id, proc->proc_id, proc->registers[REG_PC]);
#endif
            exec_mov(vm, proc, instr);
            break;
        case ADD:
#ifdef DEBUG
            fprintf(stderr, "[%d:%d] %06x: ADD\n", proc->player->player_id, proc->proc_id, proc->registers[REG_PC]);
#endif
            exec_add(vm, proc, instr);
            break;
        case SUB:
#ifdef DEBUG
            fprintf(stderr, "[%d:%d] %06x: SUB\n", proc->player->player_id, proc->proc_id, proc->registers[REG_PC]);
#endif
            exec_sub(vm, proc, instr);
            break;
        case MUL:
#ifdef DEBUG
            fprintf(stderr, "[%d:%d] %06x: MUL\n", proc->player->player_id, proc->proc_id, proc->registers[REG_PC]);
#endif
            exec_mul(vm, proc, instr);
            break;
        case DIV:
#ifdef DEBUG
            fprintf(stderr, "[%d:%d] %06x: DIV\n", proc->player->player_id, proc->proc_id, proc->registers[REG_PC]);
#endif
            exec_div(vm, proc, instr);
            break;
        case MOD:
#ifdef DEBUG
            fprintf(stderr, "[%d:%d] %06x: MOD\n", proc->player->player_id, proc->proc_id, proc->registers[REG_PC]);
#endif
            exec_mod(vm, proc, instr);
            break;
        case JMP:
#ifdef DEBUG
            fprintf(stderr, "[%d:%d] %06x: JMP\n", proc->player->player_id, proc->proc_id, proc->registers[REG_PC]);
#endif
            exec_jmp(vm, proc, instr);
            break;
        case JMZ:
#ifdef DEBUG
            fprintf(stderr, "[%d:%d] %06x: JMZ\n", proc->player->player_id, proc->proc_id, proc->registers[REG_PC]);
#endif
            exec_jmz(vm, proc, instr);
            break;
        case JMN:
#ifdef DEBUG
            fprintf(stderr, "[%d:%d] %06x: JMN\n", proc->player->player_id, proc->proc_id, proc->registers[REG_PC]);
#endif
            exec_jmn(vm, proc, instr);
            break;
        case DJN:
#ifdef DEBUG
            fprintf(stderr, "[%d:%d] %06x: DJN\n", proc->player->player_id, proc->proc_id, proc->registers[REG_PC]);
#endif
            exec_djn(vm, proc, instr);
            break;
        case SPL:
#ifdef DEBUG
            fprintf(stderr, "[%d:%d] %06x: SPL\n", proc->player->player_id, proc->proc_id, proc->registers[REG_PC]);
#endif
            if (proc->state == ACTIVE) {
                int new_location = exec_spl(vm, proc, instr);
                create_process(vm, processes, proc, new_location);
            }
            break;
        case CMP:
#ifdef DEBUG
            fprintf(stderr, "[%d:%d] %06x: CMP\n", proc->player->player_id, proc->proc_id, proc->registers[REG_PC]);
#endif
            exec_cmp(vm, proc, instr);
            break;
        case SEQ:
#ifdef DEBUG
            fprintf(stderr, "[%d:%d] %06x: SEQ\n", proc->player->player_id, proc->proc_id, proc->registers[REG_PC]);
#endif
            exec_seq(vm, proc, instr);
            break;
        case SNE:
#ifdef DEBUG
            fprintf(stderr, "[%d:%d] %06x: SNE\n", proc->player->player_id, proc->proc_id, proc->registers[REG_PC]);
#endif
            exec_sne(vm, proc, instr);
            break;
        case SLT:
#ifdef DEBUG
            fprintf(stderr, "[%d:%d] %06x: SLT\n", proc->player->player_id, proc->proc_id, proc->registers[REG_PC]);
#endif
            exec_slt(vm, proc, instr);
            break;
        case LDP:
#ifdef DEBUG
            fprintf(stderr, "[%d:%d] %06x: LDP\n", proc->player->player_id, proc->proc_id, proc->registers[REG_PC]);
#endif
            exec_ldp(vm, proc, instr);
            break;
        case STP:
#ifdef DEBUG
            fprintf(stderr, "[%d:%d] %06x: STP\n", proc->player->player_id, proc->proc_id, proc->registers[REG_PC]);
#endif
            exec_stp(vm, proc, instr);
            break;
        case NOP:
#ifdef DEBUG
            fprintf(stderr, "[%d:%d] %06x: NOP\n", proc->player->player_id, proc->proc_id, proc->registers[REG_PC]);
#endif
            exec_nop(vm, proc, instr);
            break;
        default:
#ifdef DEBUG
            fprintf(stderr, "[%d:%d] %06x: ILLEGAL (%02x)\n", proc->player->player_id, proc->proc_id, proc->registers[REG_PC], instr->opcode);
#endif
            // Illegal instruction
            proc->state = DEAD;
            break;
    }
    return 0;
}

void create_process(VM* vm, PROCESS* processes, PROCESS* parent, uint32_t new_location)
{
    PLAYER* player = parent->player;
    // ensure the new location is within boundaries
    if (new_location arena_start || new_location >= player->arena_end) {
#ifdef DEBUG
        fprintf(stderr, "You cannot fork outside of your area.\n");
#endif
        return;
    }
    // see if there are more slots in processes that are available
    int new_proc_id = -1;
    for (int i = 0; i player == NULL) {
            // available!
            new_proc_id = i;
            break;
        }
    }
    if (new_proc_id player = player;
    proc->proc_id = new_proc_id;
    proc->state = ACTIVE;
    for (int j = 0; j registers[j] = 0;
    }
    proc->registers[REG_PC] = new_location;
    // Update player
    player->proc_ids[player->current_procs] = new_proc_id;
    player->current_procs += 1;
#ifdef DEBUG
    fprintf(stderr, "Player %d forks a new process at location %d. It has %d active processes.\n",
            player->player_id, new_location, player->current_procs);
#endif
}

int run_game(VM* vm, PLAYER* players, PROCESS* processes)
{
    for (int i = 0; i players; ++player_id) {
            PLAYER* player = &players[player_id];
            if (player->current_procs > 0) {
                alive_players += 1;

                uint16_t proc_offset = player->next_proc_offset;
                PROCESS* proc = &processes[player->proc_ids[proc_offset]];
                if (proc->state == ACTIVE) {
                    execute_instruction(vm, processes, proc);
                }
                // if the process dies, clean up
                if (proc->state == DEAD) {
#ifdef DEBUG
                    fprintf(stderr, "%d dead...\n", proc->proc_id);
#endif
                    for (int j = proc_offset; j current_procs - 1; ++j) {
                        player->proc_ids[j] = player->proc_ids[j + 1];
                    }
                    player->current_procs--;
                    if (player->current_procs == 0) {
                        alive_players -= 1;
                    }
                }
                // Update next_proc_offset
                if (player->current_procs != 0) {
                    player->next_proc_offset = (player->next_proc_offset + 1) % player->current_procs;
                }
            }
        }

        if (alive_players == 0) {
            // tie 
            fprintf(stderr, "RESULT: Tie.\n");
            break;
        } else if (alive_players == 1) {
            // winner
            int last_alive_player = -1;
            for (int player_id = 0; player_id players; ++player_id) {
                if (players[player_id].current_procs > 0) {
                    if (last_alive_player != -1) {
                        fprintf(stderr, "Unexpected: More than one players is alive.\n");
                        _exit(1);
                    }
                    last_alive_player = player_id;
                }
            }
            fprintf(stderr, "RESULT: Player %d won.\n", last_alive_player);
            break;
        } else if (i == MAX_CYCLE - 1) {
            // last iteration but players are still alive
            fprintf(stderr, "RESULT: Tie.\n");
        }
    }
    return 0;
}

void apply_seccomp()
{
#ifndef VIS
    scmp_filter_ctx ctx = seccomp_init(SCMP_ACT_KILL);
    seccomp_rule_add(ctx, SCMP_ACT_ALLOW, SCMP_SYS(exit_group), 0);
    seccomp_rule_add(ctx, SCMP_ACT_ALLOW, SCMP_SYS(write), 0);
    seccomp_rule_add(ctx, SCMP_ACT_ALLOW, SCMP_SYS(read), 0);
    seccomp_load(ctx);
    seccomp_release(ctx);
#endif
}

int main(int argc, char** argv)
{
    VM* vm = malloc(sizeof(VM));
    PLAYER* players = malloc(sizeof(PLAYER) * 256);
    PROCESS* processes = malloc(sizeof(PROCESS) * MAX_PROCESSES);
    int player_count = argc - 2;
    const int program_start_argc = 2;

    if (argc players += 1;
    }

#ifndef VIS
    apply_seccomp();
#endif
    run_game(vm, players, processes);
    vis_finalize();
    fflush(stdout);
    fflush(stderr);
}
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `Nautilus-Institute/finals-2022`
- Path: `corewar-ni/vm/vm.c`
- Commit: `105a488841f4a22d3eef023622a3e2521923569d`
- URL: https://github.com/Nautilus-Institute/finals-2022/blob/105a488841f4a22d3eef023622a3e2521923569d/corewar-ni/vm/vm.c

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
