# src

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-770919E97A61AE2F`
> Repository: acisoru/ctfcup2025-quals
> Original path: tasks/reverse/annabelle/dev/src/main.c
> Source: https://github.com/acisoru/ctfcup2025-quals/blob/299f6cbd94b6f094eb4c8323d306c7478fdb799a/tasks/reverse/annabelle/dev/src/main.c
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** Ctfcup 2025 Quals
**Difficulty:** 

## Description

include  include  include  include  embed "../gen.bin"

## Concept

include  include  include  include  embed "../gen.bin"

## Objective

Use the documented src script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- src
- reverse_engineering

## Phases

### analysis: Review the documented script

include  include  include  include  embed "../gen.bin"

**Expected:** The script's inputs and assumptions match the target.

### exploitation: src

Run the documented src script with challenge-specific values.

```c
#include 
#include 
#include 
#include 

char SHELLCODE[] = {
#embed "../gen.bin"
};

__asm__(".globl thumb\n"
        ".text\n"
        ".type thumb, @function\n"
        "thumb:\n"
        ".cfi_startproc\n"
        "push %rbp\n"
        "mov %rsp, %rbp\n"
        "sub $264, %rsp\n"
        "jmp *%rax\n"
        ".cfi_endproc");

bool run(void *rdi, void *rsi) {
  bool success;
  __asm__ __volatile__("mov %1, %%rdi\n"
                       "mov %2, %%rsi\n"
                       "mov %%rdi, %%rax\n"
                       "add $48, %%rax\n"
                       "call thumb\n"
                       "mov %%al, %0\n"
                       : "=r"(success)
                       : "r"(rdi), "r"(rsi)
                       : "%rax", "%rbx", "%rcx", "%rdx", "%r13", "%r14", "rdi",
                         "rsi", "%r15");

  return success;
}

int main(int argc, char **argv) {
  if (argc != 2) {
    puts("no");
    return 1;
  }

  if (strlen(argv[1]) != 32) {
    puts("no");
    return 1;
  }
  size_t size = ((sizeof(SHELLCODE) + 4095) / 4096) * 4096;
  void *rdi = mmap(NULL, size, PROT_READ | PROT_WRITE | PROT_EXEC,
                   MAP_PRIVATE | MAP_ANON, -1, 0);

  if (rdi == MAP_FAILED) {
    puts("no");
    return 1;
  }
  void *rsi = mmap(NULL, size, PROT_READ | PROT_WRITE | PROT_EXEC,
                   MAP_PRIVATE | MAP_ANON, -1, 0);
  if (rsi == MAP_FAILED) {
    puts("no");
    munmap(rdi, size);
    return 1;
  }

  memcpy(rdi, argv[1], 32);
  memcpy(rdi + 32, SHELLCODE, sizeof(SHELLCODE));
  if (run(rdi, rsi)) {
    puts("yes");
  } else {
    puts("no");
    return 2;
  }
}
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `acisoru/ctfcup2025-quals`
- Path: `tasks/reverse/annabelle/dev/src/main.c`
- Commit: `299f6cbd94b6f094eb4c8323d306c7478fdb799a`
- URL: https://github.com/acisoru/ctfcup2025-quals/blob/299f6cbd94b6f094eb4c8323d306c7478fdb799a/tasks/reverse/annabelle/dev/src/main.c

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
