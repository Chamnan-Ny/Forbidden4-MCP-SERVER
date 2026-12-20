# x86

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-E028FEB6FB73EA9E`
> Repository: Nautilus-Institute/quals-2023
> Original path: crackme.tscript.dso/elvm/target/x86.c
> Source: https://github.com/Nautilus-Institute/quals-2023/blob/9d37e8d0aea3762d76c8b4ca36fce108627ce492/crackme.tscript.dso/elvm/target/x86.c
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Quals 2023
**Difficulty:** 

## Description

include  include  include  include  define EDI SP define ESI ((Reg)6) define ESP ((Reg)7)

## Concept

include  include  include  include  define EDI SP define ESI ((Reg)6) define ESP ((Reg)7)

## Objective

Use the documented x86 script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- x86
- miscellaneous

## Phases

### analysis: Review the documented script

include  include  include  include  define EDI SP define ESI ((Reg)6) define ESP ((Reg)7)

**Expected:** The script's inputs and assumptions match the target.

### exploitation: x86

Run the documented x86 script with challenge-specific values.

```c
#include 
#include 

#include 
#include 

static int REGNO[] = {
  0,  // A
  3,  // B
  1,  // C
  2,  // D
  5,  // BP
  7,  // SP - EDI
  6,  // ESI
  4   // ESP
};

#define EDI SP
#define ESI ((Reg)6)
#define ESP ((Reg)7)

static void emit_int80() {
  emit_2(0xcd, 0x80);
}

static int modr(Reg dst, Reg src) {
  return 0xc0 + REGNO[dst] + (REGNO[src] * 8);
}

static void emit_reg2(Reg dst, Reg src) {
  emit_1(modr(dst, src));
}

static void emit_zero_reg(Reg r) {
  emit_2(0x31, modr(r, r));
}

static void emit_mov_reg(Reg dst, Reg src) {
  emit_1(0x89);
  emit_reg2(dst, src);
}

static void emit_mov_imm(Reg dst, int src) {
  emit_1(0xb8 + REGNO[dst]);
  emit_le(src);
}

static void emit_mov(Reg dst, Value* src) {
  if (src->type == REG) {
    emit_mov_reg(dst, src->reg);
  } else {
    emit_mov_imm(dst, src->imm);
  }
}

static void emit_cmp_x86(Inst* inst) {
  if (inst->src.type == REG) {
    emit_2(0x39, modr(inst->dst.reg, inst->src.reg));
  } else {
    emit_2(0x81, 0xf8 + REGNO[inst->dst.reg]);
    emit_le(inst->src.imm);
  }
}

static void emit_setcc(Inst* inst, int op) {
  emit_cmp_x86(inst);
  emit_mov_imm(inst->dst.reg, 0);
  emit_3(0x0f, op, 0xc0 + REGNO[inst->dst.reg]);
}

static void emit_jcc(Inst* inst, int op, int* pc2addr, int rodata_addr) {
  if (op) {
    emit_cmp_x86(inst);
    emit_2(op, inst->jmp.type == REG ? 7 : 5);
  }

  if (inst->jmp.type == REG) {
    emit_3(0xff, 0x24, 0x85 + (REGNO[inst->jmp.reg] * 8));
    emit_le(rodata_addr);
  } else {
    emit_1(0xe9);
    emit_diff(pc2addr[inst->jmp.imm], emit_cnt() + 4);
  }
}

static void init_state_x86(Data* data) {
  emit_mov_imm(B, 0);
  // mov ECX, 1next, mp++) {
    if (data->v) {
      // mov dword [EAX+mp*4], data->v
      emit_2(0xc7, 0x80);
      emit_le(mp * 4);
      emit_le(data->v);
    }
  }

  // mov ESP, 1op) {
    case MOV:
      emit_mov(inst->dst.reg, &inst->src);
      break;

    case ADD:
      if (inst->src.type == REG) {
        emit_1(0x01);
        emit_reg2(inst->dst.reg, inst->src.reg);
      } else {
        emit_2(0x81, 0xc0 + REGNO[inst->dst.reg]);
        emit_le(inst->src.imm);
      }
      emit_2(0x81, 0xe0 + REGNO[inst->dst.reg]);
      emit_le(0xffffff);
      break;

    case SUB:
      if (inst->src.type == REG) {
        emit_1(0x29);
        emit_reg2(inst->dst.reg, inst->src.reg);
      } else {
        emit_2(0x81, 0xe8 + REGNO[inst->dst.reg]);
        emit_le(inst->src.imm);
      }
      emit_2(0x81, 0xe0 + REGNO[inst->dst.reg]);
      emit_le(0xffffff);
      break;

    case LOAD:
      emit_1(0x8b);
      goto store_load_common;

    case STORE:
      emit_1(0x89);
    store_load_common:
      if (inst->src.type == REG) {
        emit_2(4 + (REGNO[inst->dst.reg] * 8),
               0x86 + (REGNO[inst->src.reg] * 8));
      } else {
        emit_1(0x86 + (REGNO[inst->dst.reg] * 8));
        emit_le(inst->src.imm * 4);
      }
      break;

    case PUTC:
      // push EDI
      emit_1(0x57);
      emit_mov(EDI, &inst->src);
      // push EAX, ECX, EDX, EBX, EDI
      emit_5(0x50, 0x51, 0x52, 0x53, 0x57);
      emit_mov_imm(B, 1);  // stdout
      emit_mov_reg(C, ESP);
      emit_mov_imm(D, 1);
      emit_mov_imm(A, 4);  // write
      emit_int80();
      // pop EDI, EBX, EDX, ECX, EAX
      emit_5(0x5f, 0x5b, 0x5a, 0x59, 0x58);
      // pop EDI
      emit_1(0x5f);
      break;

    case GETC:
      // push EDI
      emit_1(0x57);
      // push EAX, ECX, EDX, EBX
      emit_4(0x50, 0x51, 0x52, 0x53);
      // push 0
      emit_2(0x6a, 0x00);
      emit_mov_imm(B, 0);  // stdin
      emit_mov_reg(C, ESP);
      emit_mov_imm(D, 1);
      emit_mov_imm(A, 3);  // read
      emit_int80();

      // pop EDI
      emit_1(0x5f);
      emit_mov_imm(B, 0);
      // cmp EAX, 1
      emit_3(0x83, 0xf8, 0x01);
      // cmovnz EDI, EBX
      emit_3(0x0f, 0x45, 0xfb);

      // pop EBX, EDX, ECX, EAX
      emit_4(0x5b, 0x5a, 0x59, 0x58);
      emit_mov_reg(inst->dst.reg, EDI);
      // pop EDI
      emit_1(0x5f);
      break;

    case EXIT:
      emit_mov_imm(B, 0);
      emit_mov_imm(A, 1);  // exit
      emit_int80();
      break;

    case DUMP:
      break;

    case EQ:
      emit_setcc(inst, 0x94);
      break;

    case NE:
      emit_setcc(inst, 0x95);
      break;

    case LT:
      emit_setcc(inst, 0x9c);
      break;

    case GT:
      emit_setcc(inst, 0x9f);
      break;

    case LE:
      emit_setcc(inst, 0x9e);
      break;

    case GE:
      emit_setcc(inst, 0x9d);
      break;

    case JEQ:
      emit_jcc(inst, 0x75, pc2addr, rodata_addr);
      break;

    case JNE:
      emit_jcc(inst, 0x74, pc2addr, rodata_addr);
      break;

    case JLT:
      emit_jcc(inst, 0x7d, pc2addr, rodata_addr);
      break;

    case JGT:
      emit_jcc(inst, 0x7e, pc2addr, rodata_addr);
      break;

    case JLE:
      emit_jcc(inst, 0x7f, pc2addr, rodata_addr);
      break;

    case JGE:
      emit_jcc(inst, 0x7c, pc2addr, rodata_addr);
      break;

    case JMP:
      emit_jcc(inst, 0, pc2addr, rodata_addr);
      break;

    default:
      error("oops");
  }
}

void target_x86(Module* module) {
  emit_reset();
  init_state_x86(module->data);

  int pc_cnt = 0;
  for (Inst* inst = module->text; inst; inst = inst->next) {
    pc_cnt++;
  }

  int* pc2addr = calloc(pc_cnt, sizeof(int));
  int prev_pc = -1;
  for (Inst* inst = module->text; inst; inst = inst->next) {
    if (prev_pc != inst->pc) {
      pc2addr[inst->pc] = emit_cnt();
    }
    prev_pc = inst->pc;
    x86_emit_inst(inst, pc2addr, 0);
  }

  int rodata_addr = ELF_TEXT_START + emit_cnt() + ELF_HEADER_SIZE;

  emit_elf_header(3, emit_cnt() + pc_cnt * 4);

  emit_reset();
  emit_start();
  init_state_x86(module->data);

  for (Inst* inst = module->text; inst; inst = inst->next) {
    x86_emit_inst(inst, pc2addr, rodata_addr);
  }

  for (int i = 0; i < pc_cnt; i++) {
    emit_le(ELF_TEXT_START + pc2addr[i] + ELF_HEADER_SIZE);
  }
}
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `Nautilus-Institute/quals-2023`
- Path: `crackme.tscript.dso/elvm/target/x86.c`
- Commit: `9d37e8d0aea3762d76c8b4ca36fce108627ce492`
- URL: https://github.com/Nautilus-Institute/quals-2023/blob/9d37e8d0aea3762d76c8b4ca36fce108627ce492/crackme.tscript.dso/elvm/target/x86.c

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
