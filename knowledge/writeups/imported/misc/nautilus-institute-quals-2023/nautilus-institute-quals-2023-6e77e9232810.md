# php

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-523471A36C26F1C6`
> Repository: Nautilus-Institute/quals-2023
> Original path: crackme.tscript.dso/elvm/target/php.c
> Source: https://github.com/Nautilus-Institute/quals-2023/blob/9d37e8d0aea3762d76c8b4ca36fce108627ce492/crackme.tscript.dso/elvm/target/php.c
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Quals 2023
**Difficulty:** 

## Description

Array initialization wastes a lot of memory

## Concept

Array initialization wastes a lot of memory

## Objective

Use the documented php script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- php
- miscellaneous

## Phases

### analysis: Review the documented script

Array initialization wastes a lot of memory

**Expected:** The script's inputs and assumptions match the target.

### exploitation: php

Run the documented php script with challenge-specific values.

```c
#include 
#include 

static const char* PHP_REG_NAMES[] = {
  "$a", "$b", "$c", "$d", "$bp", "$sp", "$pc"
};

static void init_state_php(Data* data) {
  reg_names = PHP_REG_NAMES;
  emit_line("next, mp++) {
    if (data->v) {
      emit_line("$mem[%d] = %d;", mp, data->v);
    }
  }
  emit_line("goto main;");
}

static void php_emit_func_prologue(int func_id) {
  emit_line("");
  emit_line("proc%d:", func_id);
  inc_indent();
  emit_line("while (%d op) {
  case MOV:
    emit_line("%s = %s;", reg_names[inst->dst.reg], src_str(inst));
    break;

  case ADD:
    emit_line("%s = (%s + %s) & " UINT_MAX_STR ";",
              reg_names[inst->dst.reg],
              reg_names[inst->dst.reg],
              src_str(inst));
    break;

  case SUB:
    emit_line("%s = (%s - %s) & " UINT_MAX_STR ";",
              reg_names[inst->dst.reg],
              reg_names[inst->dst.reg],
              src_str(inst));
    break;

  case LOAD:
    emit_line("%s = @$mem[%s] ?: 0; // @undefined index as 0",
              reg_names[inst->dst.reg], src_str(inst));
    break;

  case STORE:
    emit_line("$mem[%s] = %s;", src_str(inst), reg_names[inst->dst.reg]);
    break;

  case PUTC:
    emit_line("printf(\"%%c\", %s);", src_str(inst));
    break;

  case GETC:
    emit_line("%s = ord(fgetc($stdin));",
              reg_names[inst->dst.reg]);
    break;

  case EXIT:
    emit_line("$running = false; break;");
    break;

  case DUMP:
    break;

  case EQ:
  case NE:
  case LT:
  case GT:
  case LE:
  case GE:
    emit_line("%s = (%s) | 0;",
              reg_names[inst->dst.reg], cmp_str(inst, "true"));
    break;

  case JEQ:
  case JNE:
  case JLT:
  case JGT:
  case JLE:
  case JGE:
  case JMP:
    emit_line("if (%s) $pc = %s - 1;",
              cmp_str(inst, "true"), value_str(&inst->jmp));
    break;

  default:
    error("oops");
  }
}

void target_php(Module* module) {
  init_state_php(module->data);

  int num_funcs = emit_chunked_main_loop(module->text,
                                         php_emit_func_prologue,
                                         php_emit_func_epilogue,
                                         php_emit_pc_change,
                                         php_emit_inst);

  emit_line("");
  emit_line("main:");
  emit_line("while ($running) {");
  inc_indent();
  emit_line("switch ($pc / %d | 0) {", CHUNKED_FUNC_SIZE);
  for (int i = 0; i < num_funcs; i++) {
    emit_line("case %d:", i);
    emit_line(" goto proc%d;", i);
    emit_line(" break;");
  }
  emit_line("}");
  dec_indent();
  emit_line("}");
  dec_indent();
  emit_line("});");
}
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `Nautilus-Institute/quals-2023`
- Path: `crackme.tscript.dso/elvm/target/php.c`
- Commit: `9d37e8d0aea3762d76c8b4ca36fce108627ce492`
- URL: https://github.com/Nautilus-Institute/quals-2023/blob/9d37e8d0aea3762d76c8b4ca36fce108627ce492/crackme.tscript.dso/elvm/target/php.c

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
