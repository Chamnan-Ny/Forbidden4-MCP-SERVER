# ir

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-82639BF885F2C219`
> Repository: Nautilus-Institute/quals-2023
> Original path: crackme.tscript.dso/elvm/ir/ir.c
> Source: https://github.com/Nautilus-Institute/quals-2023/blob/9d37e8d0aea3762d76c8b4ca36fce108627ce492/crackme.tscript.dso/elvm/ir/ir.c
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Quals 2023
**Difficulty:** 

## Description

include  include  include  include  include  include  include  include

## Concept

include  include  include  include  include  include  include  include

## Objective

Use the documented ir script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- ir
- miscellaneous

## Tools

file

## Phases

### analysis: Review the documented script

include  include  include  include  include  include  include  include

**Expected:** The script's inputs and assumptions match the target.

### exploitation: ir

Run the documented ir script with challenge-specific values.

```c
#include 

#include 
#include 
#include 
#include 
#include 
#include 

#include 

static bool g_split_basic_block_by_mem = false;

static char g_current_magic_comment[64];

typedef struct DataPrivate_ {
  int v;
  struct DataPrivate_* next;
  Value val;
  int lineno;
} DataPrivate;

typedef struct {
  const char* filename;
  int lineno;
  int col;
  FILE* fp;
  Table* symtab;
  int in_text;
  Inst* text;
  int pc;
  int subsection;
  DataPrivate* data;
  bool prev_boundary;
} Parser;

enum {
  DATA = LAST_OP + 1, TEXT, LONG, STRING, FILENAME, LOC
};

enum {
  REF = IMM + 1, LABEL
};

#ifdef __GNUC__
__attribute__((noreturn))
#endif
static void ir_error(Parser* p, const char* msg) {
  fprintf(stderr, "%s:%d:%d: %s\n", p->filename, p->lineno, p->col, msg);
  exit(1);
}

static int ir_getc(Parser* p) {
  int c = fgetc(p->fp);
  if (c == '\n') {
    p->lineno++;
    p->col = 0;
  } else {
    p->col++;
  }
  return c;
}

static void ir_ungetc(Parser* p, int c) {
  if (c == '\n') {
    p->lineno--;
  }
  ungetc(c, p->fp);
}

static int peek(Parser* p) {
  int c = fgetc(p->fp);
  ungetc(c, p->fp);
  return c;
}

static void skip_until_ret(Parser* p) {
  int c;
  for (;;) {
    c = ir_getc(p);
    if (c == '\n' || c == EOF)
      break;
  }
  ir_ungetc(p, c);
}

static void read_magic_comment(Parser* p) {
  int c;
  for (int i = 0;; i++) {
    if (i > 62) {
      ir_error(p, "magic comment too long");
    }
    c = ir_getc(p);
    if (c == '}') {
      g_current_magic_comment[i] = '\0';
      break;
    }
    g_current_magic_comment[i] = c;
  }
}

static void skip_ws(Parser* p) {
  int c;
  for (;;) {
    c = ir_getc(p);
    if (!isspace(c))
      break;
  }
  ir_ungetc(p, c);
}

static void read_while_ident(Parser* p, char* buf, int len) {
  while (len--) {
    int c = ir_getc(p);
    if (!isalnum(c) && c != '_' && c != '.') {
      ir_ungetc(p, c);
      *buf = 0;
      return;
    }
    *buf++ = c;
  }
  ir_error(p, "too long ident");
}

static int read_int(Parser* p, int c) {
  bool is_minus = false;
  int r = 0;
  if (c == '-') {
    is_minus = true;
    c = ir_getc(p);
    if (!isdigit(c))
      ir_error(p, "digit expected");
  }
  while ('0' next = 0;
  n->v = p->subsection;
  n->lineno = p->lineno;
  p->data->next = n;
  p->data = n;
  return n;
}

static void add_imm_data(Parser* p, int v) {
  DataPrivate* n = add_data(p);
  n->val.type = IMM;
  n->val.imm = v;
}

static void serialize_data(Parser* p, DataPrivate* data_root) {
  bool done = false;
  DataPrivate serialized_root = {};
  DataPrivate* serialized = &serialized_root;
  intptr_t mp = 0;
  for (int subsection = 0; !done; subsection++) {
    done = true;
    for (DataPrivate* data = data_root; data->next;) {
      DataPrivate* prev = data;
      data = prev->next;
      if (data->v != subsection) {
        continue;
      }
      done = false;

      prev->next = data->next;

      if (data->val.type == (ValueType)LABEL) {
        p->symtab = table_add(p->symtab, data->val.tmp, (void*)mp);
      } else {
        serialized->next = data;
        serialized = data;
        serialized->next = 0;
        mp++;
      }
      data = prev;
    }
  }

  p->symtab = table_add(p->symtab, "_edata", (void*)mp);
  serialized->next = malloc(sizeof(DataPrivate));
  serialized->next->v = mp + 1;
  serialized->next->next = 0;
  serialized->next->val.type = IMM;
  serialized->next->val.imm = mp + 1;
  data_root->next = serialized_root.next;
}

static Op get_op(Parser* p, const char* buf) {
  if (peek(p) == ':')
    return OP_UNSET;
  if (!strcmp(buf, "mov")) {
    return MOV;
  } else if (!strcmp(buf, "add")) {
    return ADD;
  } else if (!strcmp(buf, "sub")) {
    return SUB;
  } else if (!strcmp(buf, "load")) {
    return LOAD;
  } else if (!strcmp(buf, "store")) {
    return STORE;
  } else if (!strcmp(buf, "putc")) {
    return PUTC;
  } else if (!strcmp(buf, "getc")) {
    return GETC;
  } else if (!strcmp(buf, "exit")) {
    return EXIT;
  } else if (!strcmp(buf, "dump")) {
    return DUMP;
  } else if (!strcmp(buf, "jeq")) {
    return JEQ;
  } else if (!strcmp(buf, "jne")) {
    return JNE;
  } else if (!strcmp(buf, "jlt")) {
    return JLT;
  } else if (!strcmp(buf, "jgt")) {
    return JGT;
  } else if (!strcmp(buf, "jle")) {
    return JLE;
  } else if (!strcmp(buf, "jge")) {
    return JGE;
  } else if (!strcmp(buf, "jmp")) {
    return JMP;
  } else if (!strcmp(buf, "eq")) {
    return EQ;
  } else if (!strcmp(buf, "ne")) {
    return NE;
  } else if (!strcmp(buf, "lt")) {
    return LT;
  } else if (!strcmp(buf, "gt")) {
    return GT;
  } else if (!strcmp(buf, "le")) {
    return LE;
  } else if (!strcmp(buf, "ge")) {
    return GE;
  } else if (!strcmp(buf, ".text")) {
    return (Op)TEXT;
  } else if (!strcmp(buf, ".data")) {
    return (Op)DATA;
  } else if (!strcmp(buf, ".long")) {
    return (Op)LONG;
  } else if (!strcmp(buf, ".string")) {
    return (Op)STRING;
  } else if (!strcmp(buf, ".file")) {
    return (Op)FILENAME;
  } else if (!strcmp(buf, ".loc")) {
    return (Op)LOC;
  }
  return OP_UNSET;
}

static void parse_line(Parser* p, int c) {
  char buf[64];
  buf[0] = c;
  read_while_ident(p, buf + 1, 62);
  Op op = get_op(p, buf);
  if (op == (Op)TEXT) {
    p->in_text = 1;
    return;
  } else if (op == (Op)STRING) {
    if (p->in_text)
      ir_error(p, "in text");
    skip_ws(p);
    if (ir_getc(p) != '"')
      ir_error(p, "expected open '\"'");

    c = ir_getc(p);
    while (c != '"') {
      if (c == '\\') {
        c = ir_getc(p);
        if (c == 'n') {
          c = '\n';
        } else if (c == 't') {
          c = '\t';
        } else if (c == 'b') {
          c = '\b';
        } else if (c == 'f') {
          c = '\f';
        } else if (c == 'r') {
          c = '\r';
        } else if (c == '\"') {
          c = '\"';
        } else if (c == '\\') {
          c = '\\';
        } else if (c == 'x') {
          char b[3];
          b[0] = ir_getc(p);
          c = ir_getc(p);
          if (!((c >= '0' && c = 'a' && c = 'A' && c in_text) {
        if (!p->prev_boundary)
          p->pc++;
        value = p->pc;
        p->prev_boundary = true;
        p->symtab = table_add(p->symtab, strdup(buf), (void*)value);
      } else {
        DataPrivate* d = add_data(p);
        d->val.type = (ValueType)LABEL;
        d->val.tmp = strdup(buf);
      }
      return;
    }
    ir_error(p, "unknown op");
  }

  if (op val.type = (ValueType)REF;
      d->val.tmp = args[0].tmp;
    } else {
      ir_error(p, "number expected");
    }
    return;
  } else if (op == (Op)DATA) {
    if (argc == 1) {
      if (args[0].type != IMM)
        ir_error(p, "number expected");
      p->subsection = args[0].imm;
    }
    p->in_text = 0;
    return;
  }

  p->text->next = calloc(1, sizeof(Inst));
  p->text = p->text->next;
  p->text->op = op;
  p->text->pc = p->pc;
  p->text->lineno = p->lineno;
  if (g_current_magic_comment[0]) {
    p->text->magic_comment = strdup(g_current_magic_comment);
    g_current_magic_comment[0] = '\0';
  }
  p->prev_boundary = false;
  switch (op) {
    case LOAD:
    case STORE:
      if (g_split_basic_block_by_mem) {
        p->pc++;
        p->prev_boundary = true;
      }
      FALLTHROUGH;
    case MOV:
    case ADD:
    case SUB:
    case EQ:
    case NE:
    case LT:
    case GT:
    case LE:
    case GE:
      p->text->src = args[1];
      FALLTHROUGH;
    case GETC:
      p->text->dst = args[0];
      break;
    case PUTC:
      p->text->src = args[0];
    case EXIT:
    case DUMP:
      break;
    case JEQ:
    case JNE:
    case JLT:
    case JGT:
    case JLE:
    case JGE:
      p->text->dst = args[1];
      p->text->src = args[2];
      FALLTHROUGH;
    case JMP:
      p->text->jmp = args[0];
      p->pc++;
      p->prev_boundary = true;
      break;
    default:
      ir_error(p, "oops");
  }

#if 0
  dump_inst(p->text);
#endif
}

static void parse_eir(Parser* p) {
  Inst text_root = {};
  DataPrivate data_root = {};
  int c;

  p->in_text = 1;
  p->lineno = 1;
  p->text = &text_root;
  p->data = &data_root;
  p->pc = 0;
  p->prev_boundary = true;

  p->text->next = calloc(1, sizeof(Inst));
  p->text = p->text->next;
  p->text->op = JMP;
  p->text->pc = p->pc++;
  p->text->lineno = -1;
  p->text->jmp.type = (ValueType)REF;
  p->text->jmp.tmp = "main";
  p->text->next = 0;
  p->symtab = table_add(p->symtab, "main", (void*)1);

  for (;;) {
    skip_ws(p);
    c = ir_getc(p);
    if (c == EOF)
      break;

    if (c == '#') {
      c = ir_getc(p);
      if (c == '{') {
        read_magic_comment(p);
      } else {
        ir_ungetc(p, c);
      }
      skip_until_ret(p);
    } else if (c == '_' || c == '.' || isalpha(c)) {
      parse_line(p, c);
    } else {
      ir_error(p, "unexpected char");
    }
  }

  serialize_data(p, &data_root);
  p->text = text_root.next;
  p->data = data_root.next;
}

static void resolve(Value* v, Table* symtab) {
  if (v->type != (ValueType)REF)
    return;
  const char* name = (const char*)v->tmp;
  if (!table_get(symtab, name, (void*)&v->imm)) {
    fprintf(stderr, "undefined sym: %s\n", name);
    exit(1);
  }
  //fprintf(stderr, "resolved: %s %d\n", name, v->imm);
  v->type = IMM;
}

static void resolve_syms(Parser* p) {
  for (DataPrivate* data = p->data; data; data = data->next) {
    if (data->val.type == (ValueType)REF) {
      resolve(&data->val, p->symtab);
    }
    data->v = MOD24(data->val.imm);
  }

  for (Inst* inst = p->text; inst; inst = inst->next) {
    resolve(&inst->dst, p->symtab);
    resolve(&inst->src, p->symtab);
    resolve(&inst->jmp, p->symtab);
  }
}

Module* load_eir_impl(const char* filename, FILE* fp) {
  Parser parser = {
    .filename = filename,
    .fp = fp
  };
  parse_eir(&parser);
  resolve_syms(&parser);

  Module* m = malloc(sizeof(Module));
  m->text = parser.text;
  m->data = (Data*)parser.data;
  return m;
}

Module* load_eir(FILE* fp) {
  return load_eir_impl("", fp);
}

Module* load_eir_from_file(const char* filename) {
  FILE* fp = fopen(filename, "r");
  if (!fp) {
    fprintf(stderr, "no such file: %s\n", filename);
    exit(1);
  }
  Module* r = load_eir_impl(filename, fp);
  fclose(fp);
  return r;
}

void split_basic_block_by_mem() {
  g_split_basic_block_by_mem = true;
}

void dump_op(Op op, FILE* fp) {
  static const char* op_strs[] = {
    "mov", "add", "sub", "load", "store", "putc", "getc", "exit",
    "jeq", "jne", "jlt", "jgt", "jle", "jge", "jmp", "xxx",
    "eq", "ne", "lt", "gt", "le", "ge", "dump"
  };
  fprintf(fp, "%s", op_strs[op]);
}

void dump_val(Value* val, FILE* fp) {
  static const char* reg_strs[] = {
    "A", "B", "C", "D", "BP", "SP"
  };
  if (val->type == REG) {
    fprintf(fp, "%s", reg_strs[val->reg]);
  } else if (val->type == IMM) {
    fprintf(fp, "%d", val->imm);
  } else {
    fprintf(fp, "%d (type=%d)", val->imm, val->type);
  }
}

void dump_inst_fp(Inst* inst, FILE* fp) {
  dump_op(inst->op, fp);
  switch (inst->op) {
    case MOV:
    case ADD:
    case SUB:
    case LOAD:
    case STORE:
    case EQ:
    case NE:
    case LT:
    case GT:
    case LE:
    case GE:
      fprintf(fp, " ");
      dump_val(&inst->dst, fp);
      fprintf(fp, " ");
      dump_val(&inst->src, fp);
      break;
    case PUTC:
      fprintf(fp, " ");
      dump_val(&inst->src, fp);
      break;
    case GETC:
      fprintf(fp, " ");
      dump_val(&inst->dst, fp);
      break;
    case EXIT:
    case DUMP:
      break;
    case JEQ:
    case JNE:
    case JLT:
    case JGT:
    case JLE:
    case JGE:
      fprintf(fp, " ");
      dump_val(&inst->jmp, fp);
      fprintf(fp, " ");
      dump_val(&inst->dst, fp);
      fprintf(fp, " ");
      dump_val(&inst->src, fp);
      break;
    case JMP:
      fprintf(fp, " ");
      dump_val(&inst->jmp, fp);
      break;
    default:
      fprintf(fp, "oops op=%d\n", inst->op);
      exit(1);
  }
  fprintf(fp, " pc=%d @", inst->pc);
  int lineno = inst->lineno;
  // A hack to make the test for dump_ir.c.eir pass.
#ifndef __eir__
  lineno &= UINT_MAX;
#endif
  fprintf(fp, "%d\n", lineno);
}

void dump_inst(Inst* inst) {
  dump_inst_fp(inst, stderr);
}
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `Nautilus-Institute/quals-2023`
- Path: `crackme.tscript.dso/elvm/ir/ir.c`
- Commit: `9d37e8d0aea3762d76c8b4ca36fce108627ce492`
- URL: https://github.com/Nautilus-Institute/quals-2023/blob/9d37e8d0aea3762d76c8b4ca36fce108627ce492/crackme.tscript.dso/elvm/ir/ir.c

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
