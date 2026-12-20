# tm

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-086BCE596F48B796`
> Repository: Nautilus-Institute/quals-2023
> Original path: crackme.tscript.dso/elvm/target/tm.c
> Source: https://github.com/Nautilus-Institute/quals-2023/blob/9d37e8d0aea3762d76c8b4ca36fce108627ce492/crackme.tscript.dso/elvm/target/tm.c
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Quals 2023
**Difficulty:** 

## Description

The tape is laid out like this:
     ^_00000...r_0_..._0_v_0_..._0_..._a_0_..._0_v_0_..._0_..._o000...0_...$
       input   register    value       address   value         output

   The blanks between the symbols are used as scratch space.

## Concept

The tape is laid out like this:
     ^_00000...r_0_..._0_v_0_..._0_..._a_0_..._0_v_0_..._0_..._o000...0_...$
       input   register    value       address   value         output

   The blanks between the symbols are used as scratch space.

## Objective

Use the documented tm script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- tm
- miscellaneous
- Node.js

## Tools

radare2

## Phases

### analysis: Review the documented script

The tape is laid out like this:
     ^_00000...r_0_..._0_v_0_..._0_..._a_0_..._0_v_0_..._0_..._o000...0_...$
       input   register    value       address   value         output

   The blanks between the symbols are used as scratch space.

**Expected:** The script's inputs and assumptions match the target.

### exploitation: tm

Run the documented tm script with challenge-specific values.

```c
#include 
#include 
#include 
#include 

int tm_next_state;
int tm_new_state() {
  return tm_next_state++;
}
int tm_q_reject;

/* The tape is laid out like this:
     ^_00000...r_0_..._0_v_0_..._0_..._a_0_..._0_v_0_..._0_..._o000...0_...$
       input   register    value       address   value         output

   The blanks between the symbols are used as scratch space. */

typedef enum {TM_BLANK, TM_START, TM_END, TM_ZERO, TM_ONE, TM_REGISTER, TM_ADDRESS, TM_VALUE, TM_OUTPUT, TM_SRC, TM_DST, TM_NUM_SYMBOLS} tm_symbol_t;
const char *tm_symbol_names[] = {"_", "^", "$", "0", "1", "r", "a", "v", "o", "s", "d"};
const int tm_bit[2] = {TM_ZERO, TM_ONE};

const int tm_word_size = 24;

typedef enum {
  TM_SKIP_BEFORE_SRC = 1,
  TM_SKIP_AFTER_SRC = 2,
  TM_SKIP_BEFORE_DST = 4,
  TM_SKIP_AFTER_DST = 8
} tm_writemode_t;

int tm_intcmp(int x, int y) {
  if (x > y) return +1;
  else if (x =0; i--) {
    if (mode & TM_SKIP_BEFORE_DST)
      q = tm_move(q, +1, tm_new_state());
    q = tm_write(q, (1=0; i--) {
    q = tm_move(q, +1, tm_new_state());                   // _r_[0]_1 ... _v_0_1
    tm_symbol_t tm_bit = (1src and copies it to inst->dst with mode
   indicated by mode. */

int tm_copy_value(int q, Inst *inst, int mode, int r) {
  assert(inst->dst.type == REG);
  q = tm_find_register(q, inst->dst.reg, tm_new_state()); // v[_]x_x...
  if (inst->src.type == REG) {
    if (inst->dst.reg == inst->src.reg) {
      if (mode == TM_SKIP_AFTER_DST) {
	// Copy each tm_bit to the cell to its left
	int q_end = tm_new_state(), q_next = q;
	q = tm_move(q, +1, tm_new_state());
	tm_move_if2(q, TM_ZERO, +1, q_next, TM_ONE, +1, q_next, -1, q_end);
	q = q_end;
	q = tm_move(q, -1, tm_new_state());
	q_next = q;
	int q0 = tm_new_state(), q1 = tm_new_state();
	q_end = tm_new_state();
	tm_move_if2(q, TM_ZERO, -1, q0, TM_ONE, -1, q1, +1, q_end);
	tm_write(q0, TM_ZERO, -1, q_next);
	tm_write(q1, TM_ONE,  -1, q_next);
	q = q_end;
	tm_move_if2(q, TM_ZERO, +1, q, TM_ONE, +1, q, 0, r);
      } else {
	// Do nothing
	tm_noop(q, r);
      }
    } else {
      q = tm_write(q, TM_DST, -1, tm_new_state());
      q = tm_find_register(q, inst->src.reg, tm_new_state());
      q = tm_copy(q, tm_intcmp(inst->dst.reg, inst->src.reg), TM_SKIP_BEFORE_SRC|mode, r);
    }
  } else if (inst->src.type == IMM) {
    q = tm_write_tm_bits(q, inst->src.imm, tm_word_size, mode, r);
  } else
    error("invalid src type");
  return r;
}

/* Add/subtract binary number in scratch cells to/from binary number
   in main cells, while erasing the scratch cells. */

int tm_addsub(int q, int c, int r) {
  assert (c == -1 || c == +1);

  // Go to end of numbers
  int q_end = tm_new_state();
  q = tm_move_if2(q, TM_ZERO, +1, q, TM_ONE, +1, q, -1, q_end);

  // Perform the operation, putting result in scratch cells

  // Carry tm_bit
  int carry[2] = {q, tm_new_state()};
  if (c == -1) { int tmp = carry[0]; carry[0] = carry[1]; carry[1] = tmp; }

  // Carry tm_bit plus tm_bit from first number
  int inter[3] = {tm_new_state(), tm_new_state(), tm_new_state()};

  int q_shift = tm_new_state();
  for (int a=0; a>1]);
    }
  c = 0;

  // Shift scratch cells to main cells
  int q0 = tm_new_state(), q1 = tm_new_state();
  q = q_shift;
  tm_write_if2(q, TM_ZERO, TM_BLANK, +1, q0, TM_ONE, TM_BLANK, +1, q1, TM_BLANK, 0, r);
  q0 = tm_write(q0, TM_ZERO, +1, q);
  q1 = tm_write(q1, TM_ONE,  +1, q);
  return r;
}

/* Compare binary number in scratch cells to binary number in main
   cells, while erasing the scratch cells. */

int tm_compare(int q, Op op, int r_true, int r_false) {
  int q_lt, q_eq, q_gt;
  switch (op) {
  case JEQ: case EQ: q_lt = r_false; q_eq = r_true;  q_gt = r_false; break;
  case JNE: case NE: q_lt = r_true;  q_eq = r_false; q_gt = r_true;  break;
  case JLT: case LT: q_lt = r_true;  q_eq = r_false; q_gt = r_false; break;
  case JGE: case GE: q_lt = r_false; q_eq = r_true;  q_gt = r_true;  break;
  case JGT: case GT: q_lt = r_false; q_eq = r_false; q_gt = r_true;  break;
  case JLE: case LE: q_lt = r_true;  q_eq = r_true;  q_gt = r_false; break;
  default: error("invalid comparison operation");
  }

  int q_nexttm_bit = q;
  int q0 = tm_new_state(), q1 = tm_new_state();
  int erase_gt = tm_new_state(), erase_lt = tm_new_state();
  tm_write_if2(q, TM_ZERO, TM_BLANK, +1, q0, TM_ONE, TM_BLANK, +1, q1, TM_BLANK, 0, q_eq);
  tm_move_if2(q0, TM_ZERO, +1, q_nexttm_bit, TM_ONE, +1, erase_gt, 0, tm_q_reject);
  tm_move_if2(q1, TM_ZERO, +1, erase_lt, TM_ONE, +1, q_nexttm_bit, 0, tm_q_reject);
  tm_erase_tm_bits(erase_lt, q_lt);
  tm_erase_tm_bits(erase_gt, q_gt);
  return r_true;
}

/* Test whether main cells are equal to scratch cells, without erasing
   scratch cells. */

int tm_equal(int q, int r_eq, int r_ne) {
  int q_nexttm_bit = q;
  int q0 = tm_new_state(), q1 = tm_new_state();
  tm_move_if2(q, TM_ZERO, +1, q0, TM_ONE, +1, q1, 0, r_eq);
  tm_move_if2(q0, TM_ZERO, +1, q_nexttm_bit, TM_ONE, +1, r_ne, 0, tm_q_reject);
  tm_move_if2(q1, TM_ZERO, +1, r_ne, TM_ONE, +1, q_nexttm_bit, 0, tm_q_reject);
  return r_eq;
}

/* Reads address from current location on tape, and finds the memory
   location with that address, creating a new memory location if
   necessary. */

int tm_find_memory_indirect(int q, int reg, int r) {
  // mark first address as TM_DST
  int q_append = tm_new_state();
  q = tm_find(q, +1, TM_ADDRESS, tm_new_state(), q_append);
  q = tm_move(q, +1, tm_new_state());
  q = tm_write(q, TM_DST, -1, tm_new_state());
  q = tm_find_register(q, reg, tm_new_state());

  q = tm_copy(q, +1, TM_SKIP_BEFORE_SRC|TM_SKIP_AFTER_DST, tm_new_state()); // _axyxyxy...[_]v_z_z_z...

  // compare addresses
  int q_nextaddr = tm_new_state();
  int q_compare = q;
  q = tm_find(q, -1, TM_ADDRESS, tm_new_state(), tm_q_reject);
  q = tm_move(q, +1, tm_new_state());
  q = tm_equal(q, tm_new_state(), q_nextaddr);

  // if equal: move right to value
  q = tm_move(q, +1, tm_new_state());
  tm_move(q, +1, r);

  // if not equal: 
  // mark next address as TM_DST
  q = q_nextaddr;
  q = tm_find(q, +1, TM_ADDRESS, tm_new_state(), q_append);
  q = tm_move(q, +1, tm_new_state());
  q = tm_write(q, TM_DST, -1, tm_new_state());

  // return to previous address
  q = tm_move(q, -1, tm_new_state());
  q = tm_move(q, -1, tm_new_state());
  q = tm_find(q, -1, TM_ADDRESS, tm_new_state(), tm_q_reject);
  q = tm_move(q, +1, tm_new_state());
  
  // move address
  tm_copy(q, +1, TM_SKIP_AFTER_SRC|TM_SKIP_AFTER_DST, q_compare);

  // if no more addresses: create new memory location
  q = q_append;
  q = tm_write(q, TM_ADDRESS, +1, tm_new_state());
  q = tm_write(q, TM_DST, -1, tm_new_state());
  q = tm_move(q, -1, tm_new_state());
  q = tm_find(q, -1, TM_ADDRESS, tm_new_state(), tm_q_reject);
  q = tm_move(q, +1, tm_new_state());
  q = tm_copy(q, +1, TM_SKIP_AFTER_SRC|TM_SKIP_BEFORE_DST, tm_new_state());
  q = tm_move(q, +1, tm_new_state());
  q = tm_write(q, TM_VALUE, +1, tm_new_state());
  q = tm_write_tm_bits(q, 0, tm_word_size, TM_SKIP_BEFORE_DST, tm_new_state());
  q = tm_move(q, +1, tm_new_state());
  q = tm_write(q, TM_END, -1, tm_new_state());
  q = tm_find(q, -1, TM_VALUE, tm_new_state(), tm_q_reject);
  tm_move(q, +1, r);
  return r;
}

/* Create the trie node corresponding to the first (tm_word_size-h) tm_bits of i.
   Returns the trie node.
 */

int tm_make_jmpreg(int pc_max, int h, int i) {
  if (h == 0) {
    return i;
  } else {
    int q_new = tm_new_state();
    int q = tm_transition(q_new, TM_BLANK, TM_BLANK, +1, tm_new_state());
    int q0 = tm_make_jmpreg(pc_max, h-1, i);
    tm_transition(q, TM_ZERO, TM_ZERO, +1, q0);
    if (i+(1text; inst; inst = inst->next)
    if (inst->pc >= pc_max)
      pc_max = inst->pc;
  tm_next_state = pc_max+1;
  tm_q_reject = tm_new_state();

  tm_comment("trie for jmp reg");
  int q_jmpreg = tm_make_jmpreg(pc_max, tm_word_size, 0);

  int q = 0; // start state (pc 0)

  tm_comment("beginning-of-tape and input string");

  // Insert TM_START and a single scratch cell before input string
  q = tm_insert(q, TM_START, +1, tm_new_state());
  q = tm_rewind(q, tm_new_state());
  q = tm_move(q, +1, tm_new_state());
  q = tm_insert(q, TM_BLANK, +1, tm_new_state());
  q = tm_write(q, TM_END, 0, tm_new_state());

  // Initialize registers
  for (Reg reg=0; regdata;
  int mp = 0;
  while (data) {
    if (0 v && data->v v))
      tm_comment("address %d value %d '%c'", mp, data->v, data->v);
    else
      tm_comment("address %d value %d", mp, data->v);
    q = tm_new_location(q, TM_ADDRESS, mp, tm_word_size, data->v, tm_new_state());
    data = data->next;
    mp++;
  }
  q = tm_write(q, TM_BLANK, +1, tm_new_state());
  q = tm_write(q, TM_END, -1, tm_new_state());
  q = tm_rewind(q, tm_new_state());

  int prev_pc = 0;
  for (Inst* inst = module->text; inst; inst = inst->next) {
    printf("// "); dump_inst_fp(inst, stdout);

    // If new pc, transition to state corresponding to new pc
    if (inst->pc != prev_pc && q != inst->pc)
      q = tm_noop(q, inst->pc);
    prev_pc = inst->pc;

    q = tm_rewind(q, tm_new_state());

    switch (inst->op) {

    case MOV:
      q = tm_copy_value(q, inst, TM_SKIP_BEFORE_DST, tm_new_state());
      break;

    case ADD:
    case SUB:
      q = tm_copy_value(q, inst, TM_SKIP_AFTER_DST, tm_new_state());
      // ok not to go to beginning of value
      if (inst->op == ADD)
	q = tm_addsub(q, +1, tm_new_state());
      else if (inst->op == SUB)
	q = tm_addsub(q, -1, tm_new_state());
      break;

    case LOAD:
      assert (inst->dst.type == REG);
      if (inst->src.type == REG) {
	q = tm_find_memory_indirect(q, inst->src.reg, tm_new_state());
      } else if (inst->src.type == IMM) {
	q = tm_find_memory(q, inst->src.imm, tm_new_state());
      } else
	error("invalid src type");
      q = tm_write(q, TM_SRC, -1, tm_new_state());
      q = tm_find_register(q, inst->dst.reg, tm_new_state());
      q = tm_write(q, TM_DST, +1, tm_new_state());
      q = tm_move(q, +1, tm_new_state());
      q = tm_find(q, +1, TM_SRC, tm_new_state(), tm_q_reject);
      q = tm_copy(q, -1, TM_SKIP_BEFORE_SRC|TM_SKIP_BEFORE_DST, tm_new_state());
      break;

    case STORE:
      assert (inst->dst.type == REG);
      if (inst->src.type == REG) {
	q = tm_find_memory_indirect(q, inst->src.reg, tm_new_state());
      } else if (inst->src.type == IMM) {
	q = tm_find_memory(q, inst->src.imm, tm_new_state());
      } else
	error("invalid dst type");
      q = tm_write(q, TM_DST, -1, tm_new_state());
      q = tm_move(q, +1, tm_new_state());
      q = tm_find_register(q, inst->dst.reg, tm_new_state());
      q = tm_copy(q, +1, TM_SKIP_BEFORE_SRC|TM_SKIP_BEFORE_DST, tm_new_state());
      break;

    case GETC:
      // Mark last 8 tm_bits of register as TM_DST
      assert (inst->dst.type == REG);
      q = tm_find_register(q, inst->dst.reg, tm_new_state());
      q = tm_write_tm_bits(q, 0, tm_word_size-8, TM_SKIP_BEFORE_DST, tm_new_state());
      q = tm_write(q, TM_DST, -1, tm_new_state());

      // Copy next 8 tm_bits of input, if any
      int q_eof = tm_new_state(), q_done = tm_new_state();
      q = tm_rewind(q, tm_new_state());
      q = tm_move(q, +1, tm_new_state()); // ^[_]...
      q = tm_move_if(q, TM_BLANK, +1, q, 0, tm_new_state()); // ...[0] or ...[r]
      q = tm_move_if(q, TM_REGISTER, 0, q_eof, +1, tm_new_state());
      for (int i=0; isrc.type == REG) {
	q = tm_write(q, TM_DST, -1, tm_new_state());
	q = tm_find_register(q, inst->src.reg, tm_new_state());
	for (int i=0; isrc.type == IMM) {
	q = tm_write_tm_bits(q, inst->src.imm, 8, 0, tm_new_state());
      } else
	error("invalid src type");
      q = tm_write(q, TM_BLANK, +1, tm_new_state());
      q = tm_write(q, TM_END, 0, tm_new_state());
      break;

    case EXIT:
      // Consolidate output segments
      q = tm_write(q, TM_DST, +1, tm_new_state());
      int q_clear = tm_new_state();
      int q_findo = q;
      q = tm_find(q, +1, TM_OUTPUT, tm_new_state(), q_clear);
      q = tm_write(q, TM_BLANK, +1, tm_new_state());
      q = tm_copy(q, -1, 0, tm_new_state());
      tm_write(q, TM_DST, +1, q_findo);

      // Clear rest of tape
      q_clear = tm_ffwd(q_clear, tm_new_state());
      tm_write_if(q_clear, TM_DST, TM_BLANK, 0, -1, TM_BLANK, -1, q_clear);
      q = tm_new_state();
      break;

    case JEQ:
    case JNE:
    case JLT:
    case JGE:
    case JGT:
    case JLE:
      q = tm_copy_value(q, inst, TM_SKIP_AFTER_DST, tm_new_state());
      q = tm_find(q, -1, TM_VALUE, tm_new_state(), tm_q_reject);
      q = tm_move(q, +1, tm_new_state());
      if (inst->jmp.type == REG)
	error("jmp reg not implemented");
      else if (inst->jmp.type == IMM) {
	int q_false = tm_new_state();
	tm_compare(q, inst->op, inst->jmp.imm, q_false);
	q = q_false;
      } else
	error("invalid jmp type");
      break;

    case JMP:
      if (inst->jmp.type == REG)
	tm_find_register(q, inst->jmp.reg, q_jmpreg);
      else if (inst->jmp.type == IMM)
	tm_noop(q, inst->jmp.imm);
      else
	error("invalid jmp type");
      q = tm_new_state();
      break;

    case EQ:
    case NE:
    case LT:
    case GE:
    case GT:
    case LE:
      q = tm_copy_value(q, inst, TM_SKIP_AFTER_DST, tm_new_state());
      q = tm_find(q, -1, TM_VALUE, tm_new_state(), tm_q_reject);
      q = tm_move(q, +1, tm_new_state());
      int qt = tm_new_state(), qf = tm_new_state();
      q = tm_compare(q, inst->op, qt, qf);
      q = tm_new_state();
      qf = tm_find(qf, -1, TM_VALUE, tm_new_state(), tm_q_reject);
      qf = tm_move(qf, +1, tm_new_state());
      qf = tm_write_tm_bits(qf, 0, tm_word_size, TM_SKIP_BEFORE_DST, q);
      qt = tm_find(qt, -1, TM_VALUE, tm_new_state(), tm_q_reject);
      qt = tm_move(qt, +1, tm_new_state());
      qt = tm_write_tm_bits(qt, 1, tm_word_size, TM_SKIP_BEFORE_DST, q);
      break;

    case DUMP:
      break;

    default:
      error("invalid operation");
    }
  }
}
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `Nautilus-Institute/quals-2023`
- Path: `crackme.tscript.dso/elvm/target/tm.c`
- Commit: `9d37e8d0aea3762d76c8b4ca36fce108627ce492`
- URL: https://github.com/Nautilus-Institute/quals-2023/blob/9d37e8d0aea3762d76c8b4ca36fce108627ce492/crackme.tscript.dso/elvm/target/tm.c

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
