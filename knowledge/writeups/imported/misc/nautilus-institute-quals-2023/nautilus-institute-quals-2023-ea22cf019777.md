# mcfunction

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-5DFC3EE690900FFB`
> Repository: Nautilus-Institute/quals-2023
> Original path: crackme.tscript.dso/elvm/target/mcfunction.c
> Source: https://github.com/Nautilus-Institute/quals-2023/blob/9d37e8d0aea3762d76c8b4ca36fce108627ce492/crackme.tscript.dso/elvm/target/mcfunction.c
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Quals 2023
**Difficulty:** 

## Description

* NBT STORAGE SLOTS:
 * All data stored in NBT storage is stored in the namespace "MCF_NAMESPACE:elvm".
 * - mem: the main memory
 * - cache0: the first cache slot
 * - cache1: the second cache slot
 * - cachen: the nth cache slot (< MCF_CACHE_COUNT)
 * - mem_tmp: temporary storage used by memory accesses
 * - stdout: standard output, modified by putc, and flushed to chat whenever a newline is printed
 * - stdin: standard input, read by getc. Must be modified externally if you want to get any use
 *          out of it.
 * - chr: the character output of a conversion from an integer ascii value to a single-character
 *        string.
 *
 * SCOREBOARD OBJECTIVES:
 * All data stored on the scoreboard are stored inside a fake player with the same name as MCF_NAMESPACE.
 * - elvm_reg_name: The register called reg_name (there's 7 of these)
 * - elvm_tmp: A temporary value used by various operat

## Concept

* NBT STORAGE SLOTS:
 * All data stored in NBT storage is stored in the namespace "MCF_NAMESPACE:elvm".
 * - mem: the main memory
 * - cache0: the first cache slot
 * - cache1: the second cache slot
 * - cachen: the nth cache slot (< MCF_CACHE_COUNT)
 * - mem_tmp: temporary storage used by memory accesses
 * - stdout: standard output, modified by putc, and flushed to chat whenever a newline is printed
 * - stdin: standard input, read by getc. Must be modified externally if you want to get any use
 *          out of it.
 * - chr: the character output of a conversion from an integer ascii value to a single-character
 *        string.
 *
 * SCOREBOARD OBJECTIVES:
 * All data stored on the scoreboard are stored inside a fake player with the same name as MCF_NAMESPACE.
 * - elvm_reg_name: The register called reg_name (there's 7 of these)
 * - elvm_tmp: A temporary value used by various operat

## Objective

Use the documented mcfunction script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- mcfunction
- miscellaneous
- Node.js

## Phases

### analysis: Review the documented script

* NBT STORAGE SLOTS:
 * All data stored in NBT storage is stored in the namespace "MCF_NAMESPACE:elvm".
 * - mem: the main memory
 * - cache0: the first cache slot
 * - cache1: the second cache slot
 * - cachen: the nth cache slot (< MCF_CACHE_COUNT)
 * - mem_tmp: temporary storage used by memory accesses
 * - stdout: standard output, modified by putc, and flushed to chat whenever a newline is printed
 * - stdin: standard input, read by getc. Must be modified externally if you want to get any use
 *          out of it.
 * - chr: the character output of a conversion from an integer ascii value to a single-character
 *        string.
 *
 * SCOREBOARD OBJECTIVES:
 * All data stored on the scoreboard are stored inside a fake player with the same name as MCF_NAMESPACE.
 * - elvm_reg_name: The register called reg_name (there's 7 of these)
 * - elvm_tmp: A temporary value used by various operat

**Expected:** The script's inputs and assumptions match the target.

### exploitation: mcfunction

Run the documented mcfunction script with challenge-specific values.

```c
#include 
#include 
#include 
#include 

#define MCF_SOA "scoreboard objectives add "
#define MCF_SPG "scoreboard players get "
#define MCF_SPS "scoreboard players set "
#define MCF_SPA "scoreboard players add "
#define MCF_SPR "scoreboard players remove "
#define MCF_SPO "scoreboard players operation "
#define MCF_DMS "data modify storage "
#define MCF_DGS "data get storage "
#define MCF_DRS "data remove storage "
#define MCF_DMES "data merge storage "
#define MCF_EIS "execute if score "
#define MCF_EUS "execute unless score "
#define MCF_E "execute "
#define MCF_SRST "store result storage "
#define MCF_SRSC "store result score "
#define MCF_SFS "set from storage "
#define MCF_F "function "

static int MCF_CACHE_DEPTH = 5;
static int MCF_CACHE_SIZE;
static int MCF_CACHE_COUNT = 2;

static const char* MCF_NAMESPACE = "elvm";

static int MCF_FLUSH_CHAR = 10; // newline
static bool MCF_STDOUT_CHARS = 1;
static const char* MCF_STDOUT_CALLBACK = NULL;

static bool MCF_STDIN_WAIT = 1;
static const char* MCF_STDIN_CALLBACK = NULL;

/*
 * NBT STORAGE SLOTS:
 * All data stored in NBT storage is stored in the namespace "MCF_NAMESPACE:elvm".
 * - mem: the main memory
 * - cache0: the first cache slot
 * - cache1: the second cache slot
 * - cachen: the nth cache slot (= 0 && c > 6);
    out[1] = (char)0x80 | (c & (char)0x3f);
    out[2] = '\0';
  }
}

/* Gets a chain of mem_name.l.l.l...r.r.l corresponding to address loc with mem_size bits and stores it in res */
static void mcf_static_read_mem_loc(int loc, const char* mem_name, char* res, int mem_size) {
  strcpy(res, mem_name);
  for (int i = 0; i type == REG)
    emit_line(MCF_SPO "%s %s = %s %s", MCF_NAMESPACE, reg, MCF_NAMESPACE, reg_names[value->reg]);
  else if (value->type == IMM)
    emit_line(MCF_SPS "%s %s %d", MCF_NAMESPACE, reg, value->imm);
  else
    error("invalid value");
}

static void mcf_emit_mem_table_store(Value* addr, Value* value) {
  if (addr->type == IMM) {
    /* static address */
    char write_mem_loc[164];
    if (value->type == IMM) {
      /* static value */
      /* put value in main memory */
      mcf_static_write_mem_loc(addr->imm, "mem", format("%d", value->imm), write_mem_loc, 24);
      emit_line(MCF_DMES "%s:elvm %s", MCF_NAMESPACE, write_mem_loc);
      /* put value in caches if need be */
      for (int i = 0; i imm, format("cache%d", i), format("%d", value->imm), write_mem_loc,
                                 MCF_CACHE_DEPTH);
        emit_line(MCF_EIS "%s elvm_cache%d_lo matches %d if score %s elvm_cache%d_hi matches %d run " MCF_DMES "%s:elvm %s",
                  MCF_NAMESPACE, i, addr->imm & ~(MCF_CACHE_SIZE - 1), MCF_NAMESPACE, i,
                  (addr->imm & ~(MCF_CACHE_SIZE - 1)) + MCF_CACHE_SIZE, MCF_NAMESPACE, write_mem_loc);
      }
    } else {
      /* dynamic value */
      /* put value in main memory. Merge in 0 first to ensure the path exists in the tree */
      mcf_static_write_mem_loc(addr->imm, "mem", "0", write_mem_loc, 24);
      emit_line(MCF_DMES "%s:elvm %s", MCF_NAMESPACE, write_mem_loc);
      mcf_static_read_mem_loc(addr->imm, "mem", write_mem_loc, 24);
      emit_line(MCF_E MCF_SRST "%s:elvm %s int 1 run " MCF_SPG "%s %s",
                MCF_NAMESPACE, write_mem_loc, MCF_NAMESPACE, reg_names[value->reg]);
      /* put value in caches if need be, in the same way */
      for (int i = 0; i imm, format("cache%d", i), "0", write_mem_loc, MCF_CACHE_DEPTH);
        emit_line(MCF_EIS "%s elvm_cache%d_lo matches %d if score %s elvm_cache%d_hi matches %d run " MCF_DMES "%s:elvm %s",
                  MCF_NAMESPACE, i, addr->imm & ~(MCF_CACHE_SIZE - 1), MCF_NAMESPACE, i,
                  (addr->imm & ~(MCF_CACHE_SIZE - 1)) + MCF_CACHE_SIZE, MCF_NAMESPACE, write_mem_loc);
        mcf_static_read_mem_loc(addr->imm, format("cache%d", i), write_mem_loc, MCF_CACHE_DEPTH);
        emit_line(
            MCF_EIS "%s elvm_cache%d_lo matches %d if score %s elvm_cache%d_hi matches %d " MCF_SRST "%s:elvm %s int 1 run " MCF_SPG "%s %s",
            MCF_NAMESPACE, i, addr->imm & ~(MCF_CACHE_SIZE - 1), MCF_NAMESPACE, i,
            (addr->imm & ~(MCF_CACHE_SIZE - 1)) + MCF_CACHE_SIZE, MCF_NAMESPACE, write_mem_loc, MCF_NAMESPACE,
            reg_names[value->reg]);
      }
    }
  } else {
    /* dynamic address */
    mcf.used_dyn_store = 1;
    mcf_emit_set_reg("elvm_mem_addr", addr);
    mcf_emit_set_reg("elvm_param", value);
    /* try storing in each cache in turn. The elvm:storedcachedn function sets elvm_success to 1 */
    emit_line(MCF_SPS "%s elvm_success 0", MCF_NAMESPACE);
    emit_line(MCF_EIS "%s elvm_mem_addr >= %s elvm_cache0_lo if score %s elvm_mem_addr = %s elvm_cache%d_lo if score %s elvm_mem_addr type == IMM) {
    /* static address */
    /* try loading from main memory. Minecraft conveniently returns 0 if the memory path doesn't exist */
    char read_mem_loc[52];
    mcf_static_read_mem_loc(addr->imm, "mem", read_mem_loc, 24);
    emit_line(MCF_E MCF_SRSC "%s %s run " MCF_DGS "%s:elvm %s", MCF_NAMESPACE, dst_reg, MCF_NAMESPACE, read_mem_loc);
    /* try loading from each of the caches, overwriting the value from main memory if necesary */
    for (int i = 0; i imm, format("cache%d", i), read_mem_loc, MCF_CACHE_DEPTH);
      emit_line(
          MCF_EIS "%s elvm_cache%d_lo matches %d if score %s elvm_cache%d_hi matches %d " MCF_SRSC "%s %s run " MCF_DGS "%s:elvm %s",
          MCF_NAMESPACE, i, addr->imm & ~(MCF_CACHE_SIZE - 1), MCF_NAMESPACE, i,
          (addr->imm & ~(MCF_CACHE_SIZE - 1)) + MCF_CACHE_SIZE, MCF_NAMESPACE, dst_reg, MCF_NAMESPACE, read_mem_loc);
    }
  } else {
    /* dynamic address */
    mcf.used_dyn_load = 1;
    mcf_emit_set_reg("elvm_mem_addr", addr);
    /* try loading from each cache in turn. The elvm:loadcachedn function sets elvm_success to 1 */
    emit_line(MCF_SPS "%s elvm_success 0", MCF_NAMESPACE);
    emit_line(MCF_EIS "%s elvm_mem_addr >= %s elvm_cache0_lo if score %s elvm_mem_addr = %s elvm_cache%d_lo if score %s elvm_mem_addr = 1; i--) {
    emit_line(MCF_SPO "%s elvm_mem_addr /= %s elvm_two", MCF_NAMESPACE, MCF_NAMESPACE);
    emit_line(MCF_SPO "%s elvm_tmp = %s elvm_mem_addr", MCF_NAMESPACE, MCF_NAMESPACE);
    emit_line(MCF_SPO "%s elvm_tmp %%= %s elvm_two", MCF_NAMESPACE, MCF_NAMESPACE);
    emit_line(MCF_EIS "%s elvm_tmp matches 0 run " MCF_DMS "%s:elvm mem_tmp[%d].l " MCF_SFS "%s:elvm mem_tmp[%d]",
              MCF_NAMESPACE, MCF_NAMESPACE, i - 1, MCF_NAMESPACE, i);
    emit_line(MCF_EUS "%s elvm_tmp matches 0 run " MCF_DMS "%s:elvm mem_tmp[%d].r " MCF_SFS "%s:elvm mem_tmp[%d]",
              MCF_NAMESPACE, MCF_NAMESPACE, i - 1, MCF_NAMESPACE, i);
  }
  emit_line(MCF_SPO "%s elvm_mem_addr /= %s elvm_two", MCF_NAMESPACE, MCF_NAMESPACE);
  emit_line(MCF_SPO "%s elvm_mem_addr %%= %s elvm_two", MCF_NAMESPACE, MCF_NAMESPACE);
  emit_line(MCF_EIS "%s elvm_mem_addr matches 0 run " MCF_DMS "%s:elvm cache%d.l " MCF_SFS "%s:elvm mem_tmp[0]",
            MCF_NAMESPACE, MCF_NAMESPACE, cache_id, MCF_NAMESPACE);
  emit_line(MCF_EUS "%s elvm_mem_addr matches 0 run " MCF_DMS "%s:elvm cache%d.r " MCF_SFS "%s:elvm mem_tmp[0]",
            MCF_NAMESPACE, MCF_NAMESPACE, cache_id, MCF_NAMESPACE);
}

/*
 * Emit a function that loads the value at address elvm_mem_addr, in cache slot cache_id, and puts it in elvm_mem_res.
 * Modifies elvm_tmp in the process.
 */
static void mcf_emit_loadcached_function(int cache_id) {
  mcf_emit_function_header(format("%s:loadcached%d", MCF_NAMESPACE, cache_id));

  emit_line(MCF_SPS "%s elvm_success 1", MCF_NAMESPACE);

  /* make the address relative to the start of the mapped memory */
  emit_line(MCF_SPO "%s elvm_mem_addr -= %s elvm_cache%d_lo", MCF_NAMESPACE, MCF_NAMESPACE, cache_id);

  /* initialize temporary array */
  char* mem_val = (char*) malloc(3 * (MCF_CACHE_DEPTH - 1) * sizeof(char));
  strcpy(mem_val, "{}");
  for (int i = 1; i = 1; i--) {
    emit_line(MCF_SPO "%s elvm_cache%d_lo /= %s %s",
              MCF_NAMESPACE, MCF_CACHE_COUNT - 1, MCF_NAMESPACE,
              i == 22 - MCF_CACHE_DEPTH ? "elvm_2cache_size" : "elvm_two");
    emit_line(MCF_SPO "%s elvm_tmp = %s elvm_cache%d_lo", MCF_NAMESPACE, MCF_NAMESPACE, MCF_CACHE_COUNT - 1);
    emit_line(MCF_SPO "%s elvm_tmp %%= %s elvm_two", MCF_NAMESPACE, MCF_NAMESPACE);
    emit_line(MCF_EIS "%s elvm_tmp matches 0 run " MCF_DMS "%s:elvm mem_tmp[%d].l " MCF_SFS "%s:elvm mem_tmp[%d]",
              MCF_NAMESPACE, MCF_NAMESPACE, i - 1, MCF_NAMESPACE, i);
    emit_line(MCF_EUS "%s elvm_tmp matches 0 run " MCF_DMS "%s:elvm mem_tmp[%d].r " MCF_SFS "%s:elvm mem_tmp[%d]",
              MCF_NAMESPACE, MCF_NAMESPACE, i - 1, MCF_NAMESPACE, i);
  }
  emit_line(MCF_SPO "%s elvm_cache%d_lo /= %s elvm_two", MCF_NAMESPACE, MCF_CACHE_COUNT - 1, MCF_NAMESPACE);
  emit_line(MCF_SPO "%s elvm_cache%d_lo %%= %s elvm_two", MCF_NAMESPACE, MCF_CACHE_COUNT - 1, MCF_NAMESPACE);
  emit_line(MCF_EIS "%s elvm_cache%d_lo matches 0 run " MCF_DMS "%s:elvm mem.l " MCF_SFS "%s:elvm mem_tmp[0]",
            MCF_NAMESPACE, MCF_CACHE_COUNT - 1, MCF_NAMESPACE, MCF_NAMESPACE);
  emit_line(MCF_EUS "%s elvm_cache%d_lo matches 0 run " MCF_DMS "%s:elvm mem.r " MCF_SFS "%s:elvm mem_tmp[0]",
            MCF_NAMESPACE, MCF_CACHE_COUNT - 1, MCF_NAMESPACE, MCF_NAMESPACE);

  /* Shift the cache slots up by 1 */

  for (int i = MCF_CACHE_COUNT - 1; i > 0; i--) {
    emit_line(MCF_DMS "%s:elvm cache%d " MCF_SFS "%s:elvm cache%d", MCF_NAMESPACE, i, MCF_NAMESPACE, i - 1);
    emit_line(MCF_SPO "%s elvm_cache%d_lo = %s elvm_cache%d_lo", MCF_NAMESPACE, i, MCF_NAMESPACE, i - 1);
    emit_line(MCF_SPO "%s elvm_cache%d_hi = %s elvm_cache%d_hi", MCF_NAMESPACE, i, MCF_NAMESPACE, i - 1);
  }

  /* Establish cache slot 0's address range */

  emit_line(MCF_SPO "%s elvm_cache0_lo = %s elvm_mem_addr", MCF_NAMESPACE, MCF_NAMESPACE);
  emit_line(MCF_SPO "%s elvm_cache0_lo /= %s elvm_cache_size", MCF_NAMESPACE, MCF_NAMESPACE);
  emit_line(MCF_SPO "%s elvm_cache0_lo *= %s elvm_cache_size", MCF_NAMESPACE, MCF_NAMESPACE);
  emit_line(MCF_SPO "%s elvm_cache0_hi = %s elvm_cache0_lo", MCF_NAMESPACE, MCF_NAMESPACE);
  emit_line(MCF_SPA "%s elvm_cache0_hi %d", MCF_NAMESPACE, MCF_CACHE_SIZE);
  emit_line(MCF_DMS "%s:elvm cache0 set value {}", MCF_NAMESPACE);

  /* Load cache slot 0 from main memory */

  /* initialize temporary array */
  emit_line(MCF_DMS "%s:elvm mem_tmp set value [%s]", MCF_NAMESPACE, mem_val);
  free(mem_val);
  /* unwind main memory down to cache layer */
  emit_line(MCF_SPO "%s elvm_tmp = %s elvm_mem_addr", MCF_NAMESPACE, MCF_NAMESPACE);
  emit_line(MCF_EIS "%s elvm_tmp matches ..8388607 run " MCF_DMS "%s:elvm mem_tmp[0] " MCF_SFS "%s:elvm mem.l",
            MCF_NAMESPACE, MCF_NAMESPACE, MCF_NAMESPACE);
  emit_line(MCF_EUS "%s elvm_tmp matches ..8388607 run " MCF_DMS "%s:elvm mem_tmp[0] " MCF_SFS "%s:elvm mem.r",
            MCF_NAMESPACE, MCF_NAMESPACE, MCF_NAMESPACE);
  emit_line(MCF_EUS "%s elvm_tmp matches ..8388607 run " MCF_SPR "%s elvm_tmp 8388608", MCF_NAMESPACE, MCF_NAMESPACE);
  for (int i = 1; i  32)
      mcf_emit_chr_function(min, mid);
    mcf_emit_chr_function(mid, max);
  }
}

/* Gets the json text component that can print len characters from stdout. Stores the result in out */
static char* mcf_get_json_string(int len) {
  const char* out = "[";
  for (int j = 0; j op, 0);
  if (op == JNE || op == JLT || op == JGT) {
    inverted = 1;
    op = normalize_cond(op, 1);
  }

  /* simple way of applying the inversion */
  const char* if_ = inverted ? "unless" : "if";
  const char* unless = inverted ? "if" : "unless";

  const char* false_test;
  const char* true_test;
  if (inst->src.type == IMM) {
    /* we're comparing against a static value */
    const char* left_dots = op == JLE ? ".." : "";
    const char* right_dots = op == JGE ? ".." : "";
    false_test = format(MCF_E "%s score %s %s matches %s%d%s run ",
                        unless, MCF_NAMESPACE, reg_names[inst->dst.reg], left_dots, inst->src.imm, right_dots);
    true_test = format(MCF_E "%s score %s %s matches %s%d%s run ",
                       if_, MCF_NAMESPACE, reg_names[inst->dst.reg], left_dots, inst->src.imm, right_dots);
  } else {
    /* we're comparing against a dynamic value */
    const char* op_str = op == JEQ ? "=" : op == JLE ? "=";
    false_test = format(MCF_E "%s score %s %s %s %s %s run ",
                        unless, MCF_NAMESPACE, reg_names[inst->dst.reg], op_str, MCF_NAMESPACE, reg_names[inst->src.reg]);
    true_test = format(MCF_E "%s score %s %s %s %s %s run ",
                       if_, MCF_NAMESPACE, reg_names[inst->dst.reg], op_str, MCF_NAMESPACE, reg_names[inst->src.reg]);
  }

  if (true_first) {
    for (int i = 0; i op) {
    case MOV: {
      mcf_emit_set_reg(reg_names[inst->dst.reg], &inst->src);
      break;
    }

    case ADD: {
      const char* dst = reg_names[inst->dst.reg];
      if (inst->src.type == IMM) {
        /* static value */
        if (inst->src.imm & UINT_MAX) { /* is there actually any addition to do? Also guard against -2^31 */
          if (inst->src.imm src.imm);
          else
            emit_line(MCF_SPA "%s %s %d", MCF_NAMESPACE, dst, inst->src.imm);
        }
      } else {
        /* dynamic value */
        emit_line(MCF_SPO "%s %s += %s %s", MCF_NAMESPACE, dst, MCF_NAMESPACE, reg_names[inst->src.reg]);
      }
      /* stay within the word size */
      emit_line(MCF_SPO "%s %s %%= %s elvm_uint_max", MCF_NAMESPACE, dst, MCF_NAMESPACE);
      break;
    }

    case SUB: {
      const char* dst = reg_names[inst->dst.reg];
      if (inst->src.type == IMM) {
        /* static value */
        if (inst->src.imm & UINT_MAX) { /* is there actually any subtraction to do? Also guard against -2^31 */
          if (inst->src.imm src.imm);
          else
            emit_line(MCF_SPR "%s %s %d", MCF_NAMESPACE, dst, inst->src.imm);
        }
      } else {
        /* dynamic value */
        emit_line(MCF_SPO "%s %s -= %s %s", MCF_NAMESPACE, dst, MCF_NAMESPACE, reg_names[inst->src.reg]);
      }
      /* stay within the word size */
      emit_line(MCF_SPO "%s %s %%= %s elvm_uint_max", MCF_NAMESPACE, dst, MCF_NAMESPACE);
      break;
    }

    case LOAD: {
      mcf_emit_mem_table_load(reg_names[inst->dst.reg], &inst->src);
      break;
    }

    case STORE: {
      mcf_emit_mem_table_store(&inst->src, &inst->dst);
      break;
    }

    case EXIT: {
      mcf.was_jump = 1;
      emit_line(MCF_SPS "%s elvm_pc -1", MCF_NAMESPACE);
      break;
    }

    case PUTC: {
      if (inst->src.type == IMM) {
        /* static value */
        int val = inst->src.imm;
        if (val == MCF_FLUSH_CHAR) {
          mcf.used_flush_function = 1;
          emit_line(MCF_F "%s:flush", MCF_NAMESPACE);
        } else {
          if (MCF_STDOUT_CHARS) {
            char ch[3];
            mcf_char_to_string((signed char) val, ch);
            emit_line(MCF_DMS "%s:elvm stdout append value \"%s\"", MCF_NAMESPACE, ch);
            if (MCF_STDOUT_CALLBACK) {
              emit_line(MCF_DMS "%s:elvm chr set value \"%s\"", MCF_NAMESPACE, ch);
            }
          } else {
            emit_line(MCF_DMS "%s:elvm stdout append value %d", MCF_NAMESPACE, val);
          }
        }
        if (MCF_STDOUT_CALLBACK) {
          emit_line(MCF_SPS "%s elvm_param %d", MCF_NAMESPACE, val);
          emit_line(MCF_F "%s", MCF_STDOUT_CALLBACK);
        }
      } else {
        /* dynamic value */
        if (MCF_STDOUT_CHARS || MCF_STDOUT_CALLBACK) {
          mcf_emit_set_reg("elvm_param", &inst->src);
        }
        if (MCF_FLUSH_CHAR >= 0) {
          mcf.used_flush_function = 1;
          if (MCF_STDOUT_CHARS) {
            mcf.used_dyn_int2chr = 1;
            emit_line(MCF_EUS "%s %s matches %d run " MCF_F "%s:chr",
                      MCF_NAMESPACE, reg_names[inst->src.reg], MCF_FLUSH_CHAR, MCF_NAMESPACE);
            emit_line(MCF_EUS "%s %s matches %d run " MCF_DMS "%s:elvm stdout append from storage %s:elvm chr",
                      MCF_NAMESPACE, reg_names[inst->src.reg], MCF_FLUSH_CHAR, MCF_NAMESPACE, MCF_NAMESPACE);
          } else {
            emit_line(MCF_EUS "%s %s matches %d run " MCF_DMS "%s:elvm stdout append value 0",
                      MCF_NAMESPACE, reg_names[inst->src.reg], MCF_FLUSH_CHAR, MCF_NAMESPACE);
            emit_line(MCF_EUS "%s %s matches %d " MCF_SRST "%s:elvm stdout[-1] int 1 run " MCF_SPG "%s %s",
                      MCF_NAMESPACE, reg_names[inst->src.reg], MCF_FLUSH_CHAR, MCF_NAMESPACE, MCF_NAMESPACE,
                      reg_names[inst->src.reg]);
          }
          emit_line(MCF_EIS "%s %s matches %d run " MCF_F "%s:flush",
                    MCF_NAMESPACE, reg_names[inst->src.reg], MCF_FLUSH_CHAR, MCF_NAMESPACE);
        } else {
          if (MCF_STDOUT_CHARS) {
            mcf.used_dyn_int2chr = 1;
            emit_line(MCF_F "%s:chr", MCF_NAMESPACE);
            emit_line(MCF_DMS "%s:elvm stdout append from storage %s:elvm chr", MCF_NAMESPACE, MCF_NAMESPACE);
          } else {
            emit_line(MCF_DMS "%s:elvm stdout append value 0", MCF_NAMESPACE);
            emit_line(MCF_E MCF_SRST "%s:elvm stdout[-1] int 1 run " MCF_SPG "%s %s",
                      MCF_NAMESPACE, MCF_NAMESPACE, reg_names[inst->src.reg]);
          }
        }
        if (MCF_STDOUT_CALLBACK) {
          emit_line(MCF_F "%s", MCF_STDOUT_CALLBACK);
        }
      }
      break;
    }

    case GETC: {
      if (MCF_STDIN_CALLBACK) {
        emit_line(MCF_F "%s", MCF_STDIN_CALLBACK);
      }
      if (MCF_STDIN_WAIT) {
        mcf.was_jump = 1;
        mcf.used_getc_function = 1;
        /* get the length of stdin */
        emit_line(MCF_E MCF_SRSC "%s elvm_tmp run " MCF_DGS "%s:elvm stdin", MCF_NAMESPACE, MCF_NAMESPACE);

        /*
         * If stdin is empty, schedule code to be run next tick when it might not be empty, and tell it to return
         * to this instruction.
         */
        emit_line(MCF_EIS "%s elvm_tmp matches 0 run schedule function %s:getc_reenter 1", MCF_NAMESPACE, MCF_NAMESPACE);
        emit_line(MCF_EIS "%s elvm_tmp matches 0 run " MCF_SPS "%s elvm_getc_pc %d",
                  MCF_NAMESPACE, MCF_NAMESPACE, inst->pc);
        emit_line(MCF_EIS "%s elvm_tmp matches 0 run " MCF_SPS "%s elvm_pc -1", MCF_NAMESPACE, MCF_NAMESPACE);

        /*
         * Otherwise, remove elvm_getc_pc to ensure we aren't waiting for a character, and move it into the
         * destination register.
         */
        emit_line(MCF_EUS "%s elvm_tmp matches 0 " MCF_SRSC "%s %s run " MCF_DGS "%s:elvm stdin[0]",
                  MCF_NAMESPACE, MCF_NAMESPACE, reg_names[inst->dst.reg], MCF_NAMESPACE);
        emit_line(MCF_EUS "%s elvm_tmp matches 0 run " MCF_DRS "%s:elvm stdin[0]", MCF_NAMESPACE, MCF_NAMESPACE);
        emit_line(MCF_EUS "%s elvm_tmp matches 0 run " MCF_SPS "%s elvm_pc %d",
                  MCF_NAMESPACE, MCF_NAMESPACE, inst->jmp.imm);
        emit_line(MCF_EUS "%s elvm_tmp matches 0 run " MCF_F "%s:func_%d", MCF_NAMESPACE, MCF_NAMESPACE, inst->jmp.imm);
      } else {
        emit_line(MCF_E MCF_SRSC "%s %s run " MCF_DGS "%s:elvm stdin[0]",
                  MCF_NAMESPACE, reg_names[inst->dst.reg], MCF_NAMESPACE);
        emit_line(MCF_DRS "%s:elvm stdin[0]", MCF_NAMESPACE);
      }
      break;
    }

    case DUMP: {
      break;
    }

    case EQ:
    case NE:
    case LT:
    case LE:
    case GT:
    case GE: {
      const char* cmd_when_false = format(MCF_SPS "%s elvm_tmp 0", MCF_NAMESPACE);
      const char* cmd_when_true = format(MCF_SPS "%s elvm_tmp 1", MCF_NAMESPACE);
      mcf_emit_test(inst, 1, &cmd_when_false, 1, &cmd_when_true, 0);
      emit_line(MCF_SPO "%s %s = %s elvm_tmp", MCF_NAMESPACE, reg_names[inst->dst.reg], MCF_NAMESPACE);
      break;
    }

    case JMP: {
      mcf.was_jump = 1;
      mcf_emit_set_reg("elvm_pc", &inst->jmp);
      if (inst->jmp.type == IMM)
        emit_line(MCF_F "%s:func_%d", MCF_NAMESPACE, inst->jmp.imm);
      break;
    }

    case JEQ:
    case JNE:
    case JLT:
    case JLE:
    case JGT:
    case JGE: {
      mcf.was_jump = 1;
      /*
       * Here we set the pc based on the condition first, then run the functions based on the pc.
       * Doing this in a different order can mess up the outcome of the test or which functions are run.
       */
      const char* cmd_when_false = format(MCF_SPS "%s elvm_pc %d", MCF_NAMESPACE, mcf.adj_pcs[inst->pc]);
      const char* cmd_when_true;
      if (inst->jmp.type == IMM)
        cmd_when_true = format(MCF_SPS "%s elvm_pc %d", MCF_NAMESPACE, inst->jmp.imm);
      else
        cmd_when_true = format(MCF_SPO "%s elvm_pc = %s %s", MCF_NAMESPACE, MCF_NAMESPACE, reg_names[inst->jmp.reg]);

      mcf_emit_test(inst, 1, &cmd_when_false, 1, &cmd_when_true, 0);

      if (mcf.adj_pcs[inst->pc] != -1)
        emit_line(MCF_EIS "%s elvm_pc matches %d run " MCF_F "%s:func_%d",
                  MCF_NAMESPACE, mcf.adj_pcs[inst->pc], MCF_NAMESPACE, mcf.adj_pcs[inst->pc]);
      if (inst->jmp.type == IMM)
        emit_line(MCF_EIS "%s elvm_pc matches %d run " MCF_F "%s:func_%d",
                  MCF_NAMESPACE, inst->jmp.imm, MCF_NAMESPACE, inst->jmp.imm);
      break;
    }

    default:
      error("oops");
  }
}

typedef union Node_ {
  struct {
    union Node_* left;
    union Node_* right;
  };
  int val;
} Node;

static void mcf_set_in_tree(Node* tree, int depth, int addr, int value) {
  if (depth == 0) {
    tree->val = value;
  } else {
    if (addr & (1 right)
        tree->right = (Node*) calloc(1, sizeof(*tree->right));
      mcf_set_in_tree(tree->right, depth - 1, addr, value);
    } else {
      if (!tree->left)
        tree->left = (Node*) calloc(1, sizeof(*tree->left));
      mcf_set_in_tree(tree->left, depth - 1, addr, value);
    }
  }
}

static char* mcf_tree_to_nbt(Node* tree, int depth) {
  if (depth == 0) {
    return format("%d", tree->val);
  }
  if (tree->left) {
    if (tree->right) {
      return format("{\"l\":%s,\"r\":%s}",
                    mcf_tree_to_nbt(tree->left, depth - 1),
                    mcf_tree_to_nbt(tree->right, depth - 1));
    } else {
      return format("{\"l\":%s}", mcf_tree_to_nbt(tree->left, depth - 1));
    }
  } else {
    if (tree->right) {
      return format("{\"r\":%s}", mcf_tree_to_nbt(tree->right, depth - 1));
    } else {
      return strdup("{}");
    }
  }
}

static void mcf_free_tree(Node* tree, int depth) {
  if (depth > 0) {
    if (tree->left)
      mcf_free_tree(tree->left, depth - 1);
    if (tree->right)
      mcf_free_tree(tree->right, depth - 1);
  }
  free(tree);
}

static void mcf_emit_memory_initialization(Data* data) {
  Node* root = (Node*) calloc(1, sizeof(*root));

  for (int mp = 0; data; data = data->next, mp++) {
    if (data->v) {
      mcf_set_in_tree(root, 24, mp, data->v);
    }
  }

  emit_line(MCF_DMS "%s:elvm mem set value %s", MCF_NAMESPACE, mcf_tree_to_nbt(root, 24));

  mcf_free_tree(root, 24);
}

static void mcf_emit_main_function(Data* data, int pc_count) {
  mcf_emit_function_header(format("%s:main", MCF_NAMESPACE));

  /* register the registers */
  for (int i = 0; i next, p++) {
      if (cache_data->v) {
        mcf_set_in_tree(root, MCF_CACHE_DEPTH, p, cache_data->v);
      }
    }
    emit_line(MCF_DMS "%s:elvm cache%d set value %s", MCF_NAMESPACE, i, mcf_tree_to_nbt(root, MCF_CACHE_DEPTH));
    mcf_free_tree(root, MCF_CACHE_DEPTH);
  }
  emit_line(MCF_SOA "elvm_cache_size dummy");
  emit_line(MCF_SPS "%s elvm_cache_size %d", MCF_NAMESPACE, MCF_CACHE_SIZE);
  emit_line(MCF_SOA "elvm_2cache_size dummy");
  emit_line(MCF_SPS "%s elvm_2cache_size %d", MCF_NAMESPACE, MCF_CACHE_SIZE * 2);

  /* start the loop */
  emit_line(MCF_EIS "%s elvm_pc matches 0..%d run " MCF_F "%s:loop", MCF_NAMESPACE, pc_count - 1, MCF_NAMESPACE);
}

static void mcf_emit_loop_function(int pc_count) {
  mcf_emit_function_header(format("%s:loop", MCF_NAMESPACE));
  emit_line(MCF_F "%s:func_0_%d", MCF_NAMESPACE, pc_count);
  emit_line(MCF_EIS "%s elvm_pc matches 0..%d run " MCF_F "%s:loop", MCF_NAMESPACE, pc_count - 1, MCF_NAMESPACE);
}

/* Recursively emits functions which search for the right function to call based on the value of elvm_pc */
static void mcf_emit_pc_search_function(int min, int max) {
  int range = max - min;
  int mid = min + range / 2;
  mcf_emit_function_header(format("%s:func_%d_%d", MCF_NAMESPACE, min, max));

  if (range < 4) {
    /* leaf nodes */
    for (int i = 0; i < range; i++) {
      emit_line(MCF_EIS "%s elvm_pc matches %d run " MCF_F "%s:func_%d", MCF_NAMESPACE, min + i, MCF_NAMESPACE, min + i);
    }
  } else {
    /* call sub-functions and recursively emit them */
    emit_line(MCF_EIS "%s elvm_pc matches %d..%d run " MCF_F "%s:func_%d_%d",
              MCF_NAMESPACE, min, mid - 1, MCF_NAMESPACE, min, mid);
    emit_line(MCF_EIS "%s elvm_pc matches %d..%d run " MCF_F "%s:func_%d_%d",
              MCF_NAMESPACE, mid, max - 1, MCF_NAMESPACE, mid, max);
    mcf_emit_pc_search_function(min, mid);
    mcf_emit_pc_search_function(mid, max);
  }
}

static void mcf_emit_utility_functions() {
  if (mcf.used_dyn_int2chr)
    mcf_emit_chr_function(0, 256);
  if (mcf.used_flush_function)
    mcf_emit_flush_function();
  if (mcf.used_dyn_load) {
    for (int i = 0; i < MCF_CACHE_COUNT; i++) {
      mcf_emit_loadcached_function(i);
    }
  }
  if (mcf.used_dyn_store) {
    for (int i = 0; i < MCF_CACHE_COUNT; i++) {
      mcf_emit_storecached_function(i);
    }
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `Nautilus-Institute/quals-2023`
- Path: `crackme.tscript.dso/elvm/target/mcfunction.c`
- Commit: `9d37e8d0aea3762d76c8b4ca36fce108627ce492`
- URL: https://github.com/Nautilus-Institute/quals-2023/blob/9d37e8d0aea3762d76c8b4ca36fce108627ce492/crackme.tscript.dso/elvm/target/mcfunction.c

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
