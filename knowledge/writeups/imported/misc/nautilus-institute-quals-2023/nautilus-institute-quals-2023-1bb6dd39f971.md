# eli

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-5D0E282011507708`
> Repository: Nautilus-Institute/quals-2023
> Original path: crackme.tscript.dso/elvm/ir/eli.c
> Source: https://github.com/Nautilus-Institute/quals-2023/blob/9d37e8d0aea3762d76c8b4ca36fce108627ce492/crackme.tscript.dso/elvm/ir/eli.c
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Quals 2023
**Difficulty:** 

## Description

include  include  include  include  include  include  ifdef __eir__ define MEMSZ 0x100000 else define MEMSZ 0x1000000 endif ifdef __GNUC__ endif

## Concept

include  include  include  include  include  include  ifdef __eir__ define MEMSZ 0x100000 else define MEMSZ 0x1000000 endif ifdef __GNUC__ endif

## Objective

Use the documented eli script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- eli
- miscellaneous

## Tools

file

## Phases

### analysis: Review the documented script

include  include  include  include  include  include  ifdef __eir__ define MEMSZ 0x100000 else define MEMSZ 0x1000000 endif ifdef __GNUC__ endif

**Expected:** The script's inputs and assumptions match the target.

### exploitation: eli

Run the documented eli script with challenge-specific values.

```c
#include 
#include 
#include 
#include 
#include 

#include 

#ifdef __eir__
#define MEMSZ 0x100000
#else
#define MEMSZ 0x1000000
#endif

int pc;
Inst* prog[65536];
int mem[MEMSZ];
int regs[6];
bool verbose;

#ifdef __GNUC__
__attribute__((noreturn))
#endif
static void error(const char* msg) {
  fprintf(stderr, "%s (pc=%d)\n", msg, pc);
  exit(1);
}

static inline void dump_regs(Inst* inst) {
  bool had_negative = false;
  static const char* REG_NAMES[] = {
    "A", "B", "C", "D", "BP", "SP"
  };
  fprintf(stderr, "PC=%d ", inst->lineno);
  for (int i = 0; i type == REG) {
    return regs[v->reg];
  } else if (v->type == IMM) {
    return v->imm;
  } else {
    error("invalid value");
  }
}

static int src(Inst* inst) {
  return value(&inst->src);
}

static int cmp(Inst* inst) {
  int op = inst->op;
  if (op >= 16)
    op -= 8;
  assert(inst->dst.type == REG);
  int d = regs[inst->dst.reg];
  int s = src(inst);
  switch (op) {
    case JEQ:
      return d == s;
    case JNE:
      return d != s;
    case JLT:
      return d  s;
    case JLE:
      return d = s;
    case JMP:
      return 1;
    default:
      error("oops");
  }
}

int main(int argc, char* argv[]) {
#if defined(NOFILE) || defined(__eir__)
  Module* m = load_eir(stdin);
#else
  if (argc >= 2 && !strcmp(argv[1], "-v")) {
    verbose = true;
    argc--;
    argv++;
  }

  if (argc data; d; d = d->next, i++) {
    mem[i] = d->v;
  }
  for (Inst* inst = m->text; inst; i++) {
    pc = inst->pc;
    prog[pc] = inst;
    for (; inst && pc == inst->pc; inst = inst->next) {}
  }

  pc = m->text->pc;
  for (;;) {
    Inst* inst = prog[pc];
    for (; inst; inst = inst->next) {
      if (verbose) {
        dump_regs(inst);
        dump_inst(inst);
      }
      int npc = -1;
      switch (inst->op) {
        case MOV:
          assert(inst->dst.type == REG);
          regs[inst->dst.reg] = src(inst);
          break;

        case ADD:
          assert(inst->dst.type == REG);
          regs[inst->dst.reg] += src(inst);
          regs[inst->dst.reg] += MEMSZ;
          regs[inst->dst.reg] %= MEMSZ;
          break;

        case SUB:
          assert(inst->dst.type == REG);
          regs[inst->dst.reg] -= src(inst);
          regs[inst->dst.reg] += MEMSZ;
          regs[inst->dst.reg] %= MEMSZ;
          break;

        case LOAD: {
          assert(inst->dst.type == REG);
          int addr = src(inst);
          if (addr dst.reg] = mem[addr];
          break;
        }

        case STORE: {
          assert(inst->dst.type == REG);
          int addr = src(inst);
          if (addr dst.reg];
          break;
        }

        case PUTC:
          putchar(src(inst));
          break;

        case GETC: {
          int c = getchar();
          regs[inst->dst.reg] = c == EOF ? 0 : c;
          regs[inst->dst.reg] += MEMSZ;
          regs[inst->dst.reg] %= MEMSZ;
          break;
        }

        case EXIT:
          exit(0);

        case DUMP:
          break;

        case EQ:
        case NE:
        case LT:
        case GT:
        case LE:
        case GE:
          regs[inst->dst.reg] = cmp(inst);
          break;

        case JEQ:
        case JNE:
        case JLT:
        case JGT:
        case JLE:
        case JGE:
        case JMP:
          if (cmp(inst)) {
            npc = value(&inst->jmp);
          }
          break;

        default:
          error("oops");
      }

      if (npc != -1) {
        pc = npc;
        break;
      }
    }
  }

  return 0;
}
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `Nautilus-Institute/quals-2023`
- Path: `crackme.tscript.dso/elvm/ir/eli.c`
- Commit: `9d37e8d0aea3762d76c8b4ca36fce108627ce492`
- URL: https://github.com/Nautilus-Institute/quals-2023/blob/9d37e8d0aea3762d76c8b4ca36fce108627ce492/crackme.tscript.dso/elvm/ir/eli.c

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
