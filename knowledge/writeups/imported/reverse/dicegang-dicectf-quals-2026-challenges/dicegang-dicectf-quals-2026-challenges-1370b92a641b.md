# solution

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-595FC671C2605BFE`
> Repository: dicegang/dicectf-quals-2026-challenges
> Original path: rev/another-onion/solution/solve.c
> Source: https://github.com/dicegang/dicectf-quals-2026-challenges/blob/308891d205d5d16329b0c0e888f430f73b35d54b/rev/another-onion/solution/solve.c
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** Dicectf Quals 2026 Challenges
**Difficulty:** 

## Description

define _GNU_SOURCE include  include  include  include  include  include  include  include  include  include  include  include  include  include  include  include "generated_config.h" define DEBUG 0 define MAX_BACKUP_PAGES 64 define SHARED_CONTEXT_SIZE 0x1000 define PAGE_BACKUP_SIZE ((uint64_t)MAX_BACKUP_PAGES * 0x1000)

## Concept

define _GNU_SOURCE include  include  include  include  include  include  include  include  include  include  include  include  include  include  include  include "generated_config.h" define DEBUG 0 define MAX_BACKUP_PAGES 64 define SHARED_CONTEXT_SIZE 0x1000 define PAGE_BACKUP_SIZE ((uint64_t)MAX_BACKUP_PAGES * 0x1000)

## Objective

Use the documented solution script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- solution
- reverse_engineering

## Phases

### analysis: Review the documented script

define _GNU_SOURCE include  include  include  include  include  include  include  include  include  include  include  include  include  include  include  include "generated_config.h" define DEBUG 0 define MAX_BACKUP_PAGES 64 define SHARED_CONTEXT_SIZE 0x1000 define PAGE_BACKUP_SIZE ((uint64_t)MAX_BACKUP_PAGES * 0x1000)

**Expected:** The script's inputs and assumptions match the target.

### exploitation: solution

Run the documented solution script with challenge-specific values.

```c
#define _GNU_SOURCE
#include 
#include 
#include 
#include 
#include 
#include 
#include 
#include 
#include 
#include 
#include 
#include 
#include 
#include 
#include 

#include "generated_config.h"

#define DEBUG 0

unsigned char read_code[] = {0x52, 0x51, 0x48, 0xc7, 0xc2, 0x0,  0x0,  0x0,
                             0x10, 0x48, 0x8b, 0xa,  0x88, 0xe,  0x48, 0xc1,
                             0xe9, 0x8,  0x48, 0x89, 0xa,  0x48, 0xc7, 0xc0,
                             0x1,  0x0,  0x0,  0x0,  0x59, 0x5a, 0xc3};
typedef void (*run_func_t)(void *);

#define MAX_BACKUP_PAGES 64
#define SHARED_CONTEXT_SIZE 0x1000
#define PAGE_BACKUP_SIZE ((uint64_t)MAX_BACKUP_PAGES * 0x1000)

struct BackupPage {
  void *original_page;
  void *backup_page;
};

struct SharedContext {
  uint64_t next_read;
  uint64_t backup_page_count;
  uint64_t next_code_start;
  uint64_t attempt_active;
  uint64_t attempt_failed;
  int next_code_breakpoint_original;
  mcontext_t stored_target_context;
  struct _libc_fpstate stored_target_fpregs __attribute__((aligned(16)));
  mcontext_t stored_driver_context;
  struct _libc_fpstate stored_driver_fpregs __attribute__((aligned(16)));
  mcontext_t stored_target_context_attempt;
  struct _libc_fpstate stored_target_context_attempt_fpregs
      __attribute__((aligned(16)));
  struct BackupPage backup_pages[MAX_BACKUP_PAGES];
};
_Static_assert(sizeof(struct SharedContext) = (uint64_t)CODE_START &&
         addr = (uint64_t)DATA_START &&
         addr stored_target_context.gregs[REG_RSP];
  uint64_t slot = rsp + 0x10;
  uint64_t stack_lo = (uint64_t)TARGET_STACK_ADDR;
  uint64_t stack_hi = stack_lo + TARGET_STACK_SIZE;
  if (slot  stack_hi) {
    return;
  }

  *(uint64_t *)slot = FAKE_ADDRS_PTR;
  uint64_t slot_offset = slot - stack_lo;
  *(uint64_t *)(TARGET_STACK_BACKUP_ADDR + slot_offset) = FAKE_ADDRS_PTR;
}

static void copy_mcontext_with_fpregs(mcontext_t *dst,
                                      struct _libc_fpstate *dst_fpregs,
                                      const mcontext_t *src) {
  *dst = *src;
  if (src->fpregs != NULL) {
    memcpy(dst_fpregs, src->fpregs, sizeof(*dst_fpregs));
  } else {
    memset(dst_fpregs, 0, sizeof(*dst_fpregs));
  }
  dst->fpregs = dst_fpregs;
}

void set_read_code() { *CUSTOM_CODE_ADDR = read_code[0]; }

void set_read_trap() { *CUSTOM_CODE_ADDR = ILLCODE_READ_TRAP; }

void trampoline_to_target() {
  mprotect(TRAMPOLINE_PAGE, 0x1000, PROT_READ);
  *TRAMPOLINE_TO_TARGET_HELPER = 1;
}

void trampoline_to_setup_initial_context() {
  mprotect(TRAMPOLINE_PAGE, 0x1000, PROT_READ);
  *TRAMPOLINE_TO_SETUP_INITIAL_CONTEXT_HELPER = 1;
}

void capture_read_context() {
  printf("Capturing read context\n");
  struct SharedContext *ctx = SHARED_CONTEXT;
  mprotect(DATA_START_PAGE, DATA_SECTION_PAGE_SIZE, PROT_READ | PROT_WRITE);
  set_read_trap();

  ctx->next_read = 0;
  ctx->backup_page_count = 0;
  ctx->next_code_start = 0;
  ctx->attempt_active = 0;
  ctx->attempt_failed = 0;
  ctx->next_code_breakpoint_original = -1;

  trampoline_to_target();
  uint64_t rsp = ctx->stored_target_context.gregs[REG_RSP];
  uint64_t ret = *(uint64_t *)(rsp);
  printf("Captured read is at %lx\n", ret);
  memcpy(TARGET_STACK_BACKUP_ADDR, TARGET_STACK_ADDR, TARGET_STACK_SIZE);
  install_fake_addrs_pointer();
  mprotect(DATA_START_PAGE, DATA_SECTION_PAGE_SIZE, PROT_READ);
  return;
}

void setup_initial_context() {
  uint64_t read_got_addr =
      ((uint64_t)READ_PLT_ADDR + 6 + *(int32_t *)((uint64_t)READ_PLT_ADDR + 2));
  *(void **)read_got_addr = CUSTOM_CODE_ADDR;
  if (MMAP_PLT_ADDR != 0) {
    uint64_t mmap_got_addr =
        ((uint64_t)MMAP_PLT_ADDR + 6 +
         *(int32_t *)((uint64_t)MMAP_PLT_ADDR + 2));
    *(void **)mmap_got_addr = mmap;
  }
  struct SharedContext *ctx = SHARED_CONTEXT;
  ctx->next_read = 0;
  ctx->backup_page_count = 0;
  ctx->next_code_start = 0;
  ctx->attempt_active = 0;
  ctx->attempt_failed = 0;
  ctx->next_code_breakpoint_original = -1;
  memset(&ctx->stored_target_context, 0, sizeof(ctx->stored_target_context));
  ctx->stored_target_context.gregs[REG_RIP] = TARGET_START_CODE_ADDR;
  ctx->stored_target_context.gregs[REG_RDI] = FAKE_ADDRS_PTR;
  // Entering run() via a context jump must mimic call ABI alignment.
  // SysV x86-64 expects RSP % 16 == 8 at function entry.
  ctx->stored_target_context.gregs[REG_RSP] =
      (uint64_t)TARGET_STACK_ADDR + TARGET_STACK_SIZE - 0x10000 - 8;
  trampoline_to_setup_initial_context();
}

int scan_direct_call_targets(const uint8_t *addr, size_t size,
                             uint64_t target) {
  int calls = 0;
  if (size  0) {
    return scan_direct_call_score(addr, scan_window, PUTCHAR_PLT_ADDR);
  }
  return scan_direct_call_score(addr, scan_window, READ_PLT_ADDR);
}

int attempt_decoding(uint16_t input, bool commit, int min_read_calls,
                     int min_putchar_calls, int min_prefix_match) {
  if (commit) {
    if (DEBUG >= 1)
      printf("Committing to decode with input %x\n", input);
  } else {
    if (DEBUG >= 1)
      printf("Attempting to decode with input %x\n", input);
  }
  set_read_code();
  mprotect(DATA_START_PAGE, DATA_SECTION_PAGE_SIZE, PROT_READ);
  struct SharedContext *ctx = SHARED_CONTEXT;
  ctx->next_read = input;
  ctx->backup_page_count = 0;
  ctx->next_code_start = 0;
  ctx->attempt_active = 1;
  ctx->attempt_failed = 0;
  ctx->next_code_breakpoint_original = -1;
  trampoline_to_target();
  ctx->attempt_active = 0;
  int disass = 0;
  if (ctx->next_code_start != 0) {
    if (ctx->next_code_breakpoint_original != -1 &&
        *(uint8_t *)ctx->next_code_start == ILLCODE_START_OF_NEXT_SECTION) {
      *(uint8_t *)ctx->next_code_start =
          (uint8_t)ctx->next_code_breakpoint_original;
    }
    disass =
        attempt_disassembling((uint8_t *)ctx->next_code_start, min_read_calls,
                              min_putchar_calls, min_prefix_match);
  }
  if (DEBUG >= 1)
    printf("Disassembled %d instructions\n", disass);

  if (commit) {
    if (ctx->attempt_failed) {
      for (int i = 0; i backup_page_count; i++) {
        struct BackupPage *bp = &ctx->backup_pages[i];
        memcpy(bp->original_page, bp->backup_page, 0x1000);
        mprotect(bp->original_page, 0x1000,
                 restore_prot_for_addr((uint64_t)bp->original_page));
      }
      memcpy(TARGET_STACK_ADDR, TARGET_STACK_BACKUP_ADDR,
             TARGET_STACK_SIZE); // restore stack
      return -1;
    }
    for (int i = 0; i backup_page_count; i++) {
      struct BackupPage *bp = &ctx->backup_pages[i];
      mprotect(bp->original_page, 0x1000,
               restore_prot_for_addr((uint64_t)bp->original_page));
    }
    copy_mcontext_with_fpregs(&ctx->stored_target_context,
                              &ctx->stored_target_fpregs,
                              &ctx->stored_target_context_attempt);
  } else {
    // printf("Attempt has %ld backup pages\n", ctx->backup_page_count);
    for (int i = 0; i backup_page_count; i++) {
      struct BackupPage *bp = &ctx->backup_pages[i];
      memcpy(bp->original_page, bp->backup_page, 0x1000);
      mprotect(bp->original_page, 0x1000,
               restore_prot_for_addr((uint64_t)bp->original_page));
    }
    memcpy(TARGET_STACK_ADDR, TARGET_STACK_BACKUP_ADDR,
           TARGET_STACK_SIZE); // restore stack
  }
  return disass;
}

void sighandler_sigsegv(int signo, siginfo_t *si, void *ucontext) {
  ucontext_t *uc = (ucontext_t *)ucontext;
  if (DEBUG >= 1)
    printf("SIGSEGV at %p, rip = %p\n", si->si_addr,
           (void *)uc->uc_mcontext.gregs[REG_RIP]);
  struct SharedContext *ctx = SHARED_CONTEXT;
  if (si->si_addr == TRAMPOLINE_TO_TARGET_HELPER) {
    // trampoline
    mprotect(TRAMPOLINE_PAGE, 0x1000, PROT_READ | PROT_WRITE);
    copy_mcontext_with_fpregs(&ctx->stored_driver_context,
                              &ctx->stored_driver_fpregs, &uc->uc_mcontext);
    uc->uc_mcontext = ctx->stored_target_context;
    if (DEBUG >= 1)
      printf("Restored target RIP is %lx, top of stack is %p\n",
             (uint64_t)uc->uc_mcontext.gregs[REG_RIP],
             *(void **)uc->uc_mcontext.gregs[REG_RSP]);
    return;
  }
  if (si->si_addr ==
      TRAMPOLINE_TO_SETUP_INITIAL_CONTEXT_HELPER) { // set up initial target
                                                    // context
    // trampoline
    mprotect(TRAMPOLINE_PAGE, 0x1000, PROT_READ | PROT_WRITE);
    uint64_t target_rip = ctx->stored_target_context.gregs[REG_RIP];
    uint64_t target_rsp = ctx->stored_target_context.gregs[REG_RSP];
    copy_mcontext_with_fpregs(&ctx->stored_target_context,
                              &ctx->stored_target_fpregs, &uc->uc_mcontext);
    ctx->stored_target_context.gregs[REG_RIP] = target_rip;
    ctx->stored_target_context.gregs[REG_RSP] = target_rsp;
    return;
  }

  void *fault_addr = si->si_addr;
  uint64_t fault_addr_int = (uint64_t)fault_addr;
  if (!(is_code_addr(fault_addr_int) || is_data_addr(fault_addr_int))) {
    if (ctx->attempt_active) {
      ctx->attempt_failed = 1;
      uc->uc_mcontext = ctx->stored_driver_context;
      return;
    }
    printf("Fault address %p is not in code/data section\n", fault_addr);
    abort();
  }

  void *fault_page_addr = (void *)(fault_addr_int & ~0xfff);
  if (ctx->next_code_start == 0 && is_code_addr(fault_addr_int)) {
    // Single-step, so that after this write, we can put in a breakpoint in the
    // next block's first instruction.
    uint64_t *eflags = (uint64_t *)(&uc->uc_mcontext.gregs[REG_EFL]);
    *eflags |= 0x0100;
    ctx->next_code_start = fault_addr_int;
  }
  if (ctx->backup_page_count >= MAX_BACKUP_PAGES) {
    if (ctx->attempt_active) {
      ctx->attempt_failed = 1;
      uc->uc_mcontext = ctx->stored_driver_context;
      return;
    }
    printf("Exceeded backup page capacity (%d)\n", MAX_BACKUP_PAGES);
    abort();
  }
  mprotect(fault_page_addr, 0x1000, write_prot_for_addr(fault_addr_int));
  struct BackupPage *bp = &ctx->backup_pages[ctx->backup_page_count];
  bp->original_page = fault_page_addr;
  bp->backup_page =
      (void *)(PAGE_BACKUP_ADDR + 0x1000 * ctx->backup_page_count);
  ctx->backup_page_count++;
  memcpy(bp->backup_page, fault_page_addr, 0x1000);
}

void sighandler_sigtrap(int signo, siginfo_t *si, void *ucontext) {
  if (DEBUG >= 1)
    printf("SIGTRAP at %p\n", si->si_addr);
  ucontext_t *uc = (ucontext_t *)ucontext;
  struct SharedContext *ctx = SHARED_CONTEXT;
  if (ctx->next_code_start == 0) {
    if (ctx->attempt_active) {
      ctx->attempt_failed = 1;
      uc->uc_mcontext = ctx->stored_driver_context;
      return;
    }
    abort();
  }
  uint8_t *code = (uint8_t *)ctx->next_code_start;
  ctx->next_code_breakpoint_original = *code;
  *code = ILLCODE_START_OF_NEXT_SECTION; // illegal opcode
  uc->uc_mcontext.gregs[REG_EFL] &= ~0x0100;
}

void sighandler_sigill(int signo, siginfo_t *si, void *ucontext) {
  if (DEBUG >= 1)
    printf("SIGILL at %p\n", si->si_addr);
  ucontext_t *uc = (ucontext_t *)ucontext;
  struct SharedContext *ctx = SHARED_CONTEXT;
  if (*(uint8_t *)si->si_addr == ILLCODE_READ_TRAP) {
    uint64_t rsp = uc->uc_mcontext.gregs[REG_RSP];
    uint64_t ret = *(uint64_t *)(rsp);
    if (DEBUG >= 1)
      printf("  .. for read trap at %lx\n", ret);

    copy_mcontext_with_fpregs(&ctx->stored_target_context,
                              &ctx->stored_target_fpregs, &uc->uc_mcontext);
    uc->uc_mcontext = ctx->stored_driver_context;
    return;
  } else if (*(uint8_t *)si->si_addr == ILLCODE_START_OF_NEXT_SECTION) {
    uint8_t *code = (uint8_t *)ctx->next_code_start;
    if (si->si_addr != code) {
      printf("SIGILL at %p, but not at expected address %p\n", si->si_addr,
             code);
      exit(1);
    }
    assert(ctx->next_code_breakpoint_original != -1);
    *code = ctx->next_code_breakpoint_original;
    copy_mcontext_with_fpregs(&ctx->stored_target_context_attempt,
                              &ctx->stored_target_context_attempt_fpregs,
                              &uc->uc_mcontext);
    uc->uc_mcontext = ctx->stored_driver_context;
    return;
  } else {
    if (ctx->attempt_active) {
      ctx->attempt_failed = 1;
      uc->uc_mcontext = ctx->stored_driver_context;
      return;
    }
    if (DEBUG >= 1)
      printf("Unknown SIGILL at %p\n", si->si_addr);
    exit(1);
  }
}

void load_from_file_section(int fd, uint8_t *addr, uint64_t size,
                            uint64_t offset) {
  lseek(fd, offset, SEEK_SET);
  while (size > 0) {
    if (DEBUG >= 1) {
      printf("Reading %lx bytes from %lx to %p\n", size, offset, addr);
    }
    ssize_t n = read(fd, addr, size);
    assert(n > 0);
    addr += n;
    size -= n;
  }
}

int compare_attempt_result(const void *a, const void *b) {
  return -(((struct AttemptResult *)a)->disass -
           ((struct AttemptResult *)b)->disass);
}

int count_positive_candidates(void) {
  int valid_candidates = 0;
  for (int c = 0; c input, result->disass);
  // }
  return ATTEMPT_RESULT[0].input;
}

int main(int argc, char **argv) {
  char const *target_path = "packed_real";
  char const *recovered_path = "recovered";
  if (argc >= 2) {
    target_path = argv[1];
  }
  if (argc >= 3) {
    recovered_path = argv[2];
  }

  int fd = open(target_path, O_RDONLY);
  assert(fd != -1);
  uint8_t *code = mmap(CODE_START_PAGE, CODE_SECTION_PAGE_SIZE,
                       PROT_READ | PROT_WRITE | PROT_EXEC,
                       MAP_PRIVATE | MAP_ANONYMOUS, -1, 0);
  assert(code != MAP_FAILED);
  load_from_file_section(fd, CODE_START, CODE_FILE_SIZE,
                         CODE_START_FILE_OFFSET);
  mprotect(CODE_START_PAGE, CODE_SECTION_PAGE_SIZE, PROT_READ | PROT_EXEC);

  uint8_t *rodata =
      mmap(RODATA_START_PAGE, RODATA_SECTION_PAGE_SIZE, PROT_READ | PROT_WRITE,
           MAP_PRIVATE | MAP_ANONYMOUS, -1, 0);
  assert(rodata != MAP_FAILED);
  load_from_file_section(fd, RODATA_START, RODATA_FILE_SIZE,
                         RODATA_START_FILE_OFFSET);
  mprotect(RODATA_START_PAGE, RODATA_SECTION_PAGE_SIZE, PROT_READ);

  uint8_t *data =
      mmap(DATA_START_PAGE, DATA_SECTION_PAGE_SIZE, PROT_READ | PROT_WRITE,
           MAP_PRIVATE | MAP_ANONYMOUS, -1, 0);
  assert(data != MAP_FAILED);
  load_from_file_section(fd, DATA_START, DATA_FILE_SIZE,
                         DATA_START_FILE_OFFSET);

  close(fd);

  uint8_t *shared =
      mmap(SHARED_CONTEXT, SHARED_CONTEXT_SIZE, PROT_READ | PROT_WRITE,
           MAP_PRIVATE | MAP_ANONYMOUS, -1, 0);
  assert(shared != MAP_FAILED);
  uint8_t *backup =
      mmap(PAGE_BACKUP_ADDR, PAGE_BACKUP_SIZE, PROT_READ | PROT_WRITE,
           MAP_PRIVATE | MAP_ANONYMOUS, -1, 0);
  assert(backup != MAP_FAILED);

  uint8_t *patches =
      mmap(CUSTOM_CODE_ADDR, 0x1000, PROT_READ | PROT_WRITE | PROT_EXEC,
           MAP_PRIVATE | MAP_ANONYMOUS, -1, 0);
  assert(patches != MAP_FAILED);
  memcpy(patches, read_code, sizeof(read_code));

  uint8_t *stack =
      mmap(TARGET_STACK_ADDR, TARGET_STACK_SIZE, PROT_READ | PROT_WRITE,
           MAP_PRIVATE | MAP_ANONYMOUS, -1, 0);
  uint8_t *stack_backup =
      mmap(TARGET_STACK_BACKUP_ADDR, TARGET_STACK_SIZE, PROT_READ | PROT_WRITE,
           MAP_PRIVATE | MAP_ANONYMOUS, -1, 0);
  uint8_t *trampoline_helper =
      mmap(TRAMPOLINE_TO_TARGET_HELPER, 0x1000, PROT_READ,
           MAP_PRIVATE | MAP_ANONYMOUS, -1, 0);

  void *attempt_result =
      mmap(ATTEMPT_RESULT, 65536 * sizeof(struct AttemptResult),
           PROT_READ | PROT_WRITE, MAP_SHARED | MAP_ANONYMOUS, -1, 0);
  assert(attempt_result != MAP_FAILED);

  {
    struct sigaction sa;
    memset(&sa, 0, sizeof(sa));
    sa.sa_flags = SA_ONSTACK | SA_SIGINFO;
    sigemptyset(&sa.sa_mask);
    sa.sa_sigaction = sighandler_sigsegv;
    sigaction(SIGSEGV, &sa, NULL);
  }
  {
    struct sigaction sa;
    memset(&sa, 0, sizeof(sa));
    sa.sa_flags = SA_ONSTACK | SA_SIGINFO;
    sigemptyset(&sa.sa_mask);
    sa.sa_sigaction = sighandler_sigtrap;
    sigaction(SIGTRAP, &sa, NULL);
  }
  {
    struct sigaction sa;
    memset(&sa, 0, sizeof(sa));
    sa.sa_flags = SA_ONSTACK | SA_SIGINFO;
    sigemptyset(&sa.sa_mask);
    sa.sa_sigaction = sighandler_sigill;
    sigaction(SIGILL, &sa, NULL);
  }

  int correct = open(recovered_path, O_WRONLY | O_CREAT | O_TRUNC, 0666);
  assert(correct != -1);

  setup_initial_context();
  capture_read_context();

  for (int i = 0; i  1) {
      int print_limit = valid_candidates input, result->disass);
      }
      return 1;
    }

    uint16_t input = ATTEMPT_RESULT[0].input;
    write(correct, &input, sizeof(input));
    int committed = attempt_decoding(input, true, min_read_calls,
                                     min_putchar_calls, min_prefix_match);
    if (committed < 0 && i + 1 < NSEGMENTS) {
      fprintf(stderr, "solver failed committing segment %d\n", i);
      return 1;
    }
    if (i + 1 < NSEGMENTS) {
      capture_read_context();
    }
  }

  return 0;
}
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `dicegang/dicectf-quals-2026-challenges`
- Path: `rev/another-onion/solution/solve.c`
- Commit: `308891d205d5d16329b0c0e888f430f73b35d54b`
- URL: https://github.com/dicegang/dicectf-quals-2026-challenges/blob/308891d205d5d16329b0c0e888f430f73b35d54b/rev/another-onion/solution/solve.c

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
