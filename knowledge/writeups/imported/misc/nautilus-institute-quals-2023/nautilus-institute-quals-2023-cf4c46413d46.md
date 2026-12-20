# bef

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-0F0194959032D6C3`
> Repository: Nautilus-Institute/quals-2023
> Original path: crackme.tscript.dso/elvm/target/bef.c
> Source: https://github.com/Nautilus-Institute/quals-2023/blob/9d37e8d0aea3762d76c8b4ca36fce108627ce492/crackme.tscript.dso/elvm/target/bef.c
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Quals 2023
**Difficulty:** 

## Description

include  include  include  include  include  include

## Concept

include  include  include  include  include  include

## Objective

Use the documented bef script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- bef
- miscellaneous

## Phases

### analysis: Review the documented script

include  include  include  include  include  include

**Expected:** The script's inputs and assumptions match the target.

### exploitation: bef

Run the documented bef script with challenge-specific values.

```c
#include 
#include 
#include 
#include 

#include 
#include 

static const uint BEF_MEM = 4782969;  // 9**7

typedef struct {
  char block[299][80];
  uint x;
  uint y;
  uint vx;
  bool was_jmp;
} Befunge;

Befunge g_bef;

static void bef_emit(uint c);

static void bef_clear_block_line(int y) {
  assert(y ');
}

static void bef_emit(uint c) {
  g_bef.block[g_bef.y][g_bef.x] = c;
  g_bef.x += g_bef.vx;
  if (g_bef.x == 10 || g_bef.x == 78) {
    g_bef.block[g_bef.y][g_bef.x] = 'v';
    g_bef.y++;
    g_bef.vx *= -1;
    bef_clear_block_line(g_bef.y);
    bef_emit(g_bef.vx == 1 ? '>' : ' 9) {
        ijs[ijlen++] = ':';
      } else {
        ijlen += bef_num_digits(j, ijs + ijlen);
      }
      if (ijlen  BEFNUMMAXFACTOR) {
    return bef_num_base9(v, c);
  }
  int f9l = bef_num_factor(v, c);
  if (0 && f9l > 3) {
    char b9[37];
    int b9l = bef_num_base9(v, b9);
    if (b9l type == REG) {
    bef_emit('0' + v->reg);
    bef_emit('0');
    bef_emit('g');
  } else {
    bef_emit_num(v->imm);
  }
}

static void bef_emit_src(Inst* inst) {
  bef_emit_value(&inst->src);
}

static void bef_emit_dst(Inst* inst) {
  bef_emit_value(&inst->dst);
}

static void bef_emit_store_reg(uint r) {
  bef_emit('0' + r);
  bef_emit('0');
  bef_emit('p');
}

static void bef_make_room() {
  uint r = g_bef.vx == 1 ? 79 - g_bef.x : g_bef.x - 10;
  if (r op, false);
  if (op == JLT || op == JGE) {
    bef_emit_src(inst);
    bef_emit_dst(inst);
    op = op == JLT ? JGT : JLE;
  } else {
    bef_emit_dst(inst);
    bef_emit_src(inst);
  }
  switch (op) {
    case JEQ:
    case JNE:
      bef_emit('-');
      break;
    case JGT:
    case JLE:
      bef_emit('`');
      break;
  }
  if (op == JEQ || op == JLE) {
    bef_emit('!');
  } else if (op == JNE && boolify) {
    bef_emit_s("!!");
  }
}

static void bef_emit_jmp(Inst* inst) {
  bef_emit_cmp(inst, 0);
  bef_make_room();
  bef_emit_s("#v_v");

  int x = g_bef.x;
  int y = g_bef.y;
  bef_clear_block_line(y + 1);
  bef_clear_block_line(y + 2);

  if (g_bef.vx == 1) {
    x -= 1;
  } else {
    x += 3;
  }

  g_bef.block[y + 2][x] = 'op) {
    case MOV:
      bef_emit_src(inst);
      bef_emit_store_reg(inst->dst.reg);
      break;

    case ADD:
      bef_emit_dst(inst);
      bef_emit_src(inst);
      bef_emit('+');
      bef_emit_uint_mod();
      bef_emit('%');
      bef_emit_store_reg(inst->dst.reg);
      break;

    case SUB:
      bef_emit_dst(inst);
      bef_emit_src(inst);
      bef_emit('-');
      bef_emit_uint_mod();
      bef_emit('+');
      bef_emit_uint_mod();
      bef_emit('%');
      bef_emit_store_reg(inst->dst.reg);
      break;

    case LOAD:
      bef_emit('0');
      bef_emit_src(inst);
      bef_emit_num(BEF_MEM);
      bef_emit('+');
      bef_emit('g');
      bef_emit_store_reg(inst->dst.reg);
      break;

    case STORE:
      bef_emit_dst(inst);
      bef_emit('0');
      bef_emit_src(inst);
      bef_emit_num(BEF_MEM);
      bef_emit('+');
      bef_emit('p');
      break;

    case PUTC:
      bef_emit_src(inst);
      bef_emit(',');
      break;

    case GETC: {
      bef_make_room();
      bef_emit_s("#v~v");
      g_bef.y++;
      bef_clear_block_line(g_bef.y);
      g_bef.x += g_bef.vx == 1 ? -3 : 3;
      bef_emit(g_bef.vx == 1 ? '>' : '' : 'dst.reg);
      break;
    }

    case EXIT:
      bef_emit('@');
      break;

    case DUMP:
      break;

    case EQ:
    case NE:
    case LT:
    case GT:
    case LE:
    case GE:
      bef_emit_cmp(inst, 1);
      bef_emit_store_reg(inst->dst.reg);
      break;

    case JEQ:
    case JNE:
    case JLT:
    case JGT:
    case JLE:
    case JGE:
      bef_emit_value(&inst->jmp);
      bef_emit_jmp(inst);
      break;

    case JMP:
      bef_emit_value(&inst->jmp);
      g_bef.was_jmp = true;
      break;

    default:
      error("oops");
  }
}

static void bef_flush_code_block() {
  if (g_bef.vx == 1) {
    g_bef.block[g_bef.y][g_bef.x] = 'v';
    g_bef.y++;
    bef_clear_block_line(g_bef.y);
    g_bef.block[g_bef.y][g_bef.x] = ':#v_$", 6);
  memcpy(g_bef.block[1], "v-1<> ", 6);
  bef_block_init();
}

static void bef_init_state(Data* data) {
  bef_block_init();
  for (uint mp = 0; data; data = data->next, mp++) {
    if (data->v) {
      bef_emit_num(data->v);
      bef_emit('0');
      bef_emit_num(mp);
      bef_emit_num(BEF_MEM);
      bef_emit('+');
      bef_emit('p');

      if (g_bef.y > 90) {
        bef_flush_code_block();
      }
    }
  }

  for (uint i = 0; i data);

  int prev_pc = -1;
  for (Inst* inst = module->text; inst; inst = inst->next) {
    if (prev_pc != inst->pc) {
      if (prev_pc == -1)
        bef_block_init();
      else
        bef_flush_code_block();
    }
    prev_pc = inst->pc;
    bef_emit_inst(inst);
  }

  bef_flush_code_block();
}
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `Nautilus-Institute/quals-2023`
- Path: `crackme.tscript.dso/elvm/target/bef.c`
- Commit: `9d37e8d0aea3762d76c8b4ca36fce108627ce492`
- URL: https://github.com/Nautilus-Institute/quals-2023/blob/9d37e8d0aea3762d76c8b4ca36fce108627ce492/crackme.tscript.dso/elvm/target/bef.c

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
