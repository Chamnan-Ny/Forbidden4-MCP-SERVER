# vuln

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-34263BDD0D8149C5`
> Repository: ImaginaryCTF/ImaginaryCTF-2023-Challenges
> Original path: Pwn/lcode/challenge/vuln.c
> Source: https://github.com/ImaginaryCTF/ImaginaryCTF-2023-Challenges/blob/4a1b779026c3b69a71bef1c8c29eb2e9f8dbee7e/Pwn/lcode/challenge/vuln.c
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `shellcode`
**Platform:** ImaginaryCTF 2023 Challenges
**Difficulty:** 

## Description

include  include  include  include  include  include  include

## Concept

include  include  include  include  include  include  include

## Objective

Use the documented vuln script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- vuln
- binary_exploitation

## Phases

### analysis: Review the documented script

include  include  include  include  include  include  include

**Expected:** The script's inputs and assumptions match the target.

### exploitation: vuln

Run the documented vuln script with challenge-specific values.

```c
#include 
#include 
#include 
#include 
#include 
#include 
#include 

void (*code)();
unsigned char used[256];
unsigned char header[] = "H1\xffH1\xf6H1\xc0H1\xdbH1\xc9H1\xd2M1\xc0M1\xc9M1\xd2M1\xdbM1\xe4M1\xedM1\xf6M1\xffH1\xed";

void __attribute__ ((constructor)) setup() {
  setvbuf(stdout,NULL,2,0);
  setvbuf(stdin,NULL,2,0);
}

int main() {
  int count = 0;
  code = mmap(0, 0x1000, 3, MAP_SHARED | MAP_ANONYMOUS , 0, 0);

  memcpy(code, header, sizeof(header));

  puts("[*] Enter your shellcode below:");

  unsigned long size = read(0, ((char*)code)+sizeof(header)-1, 0x1000);

  if (size > 0x49) {
    puts("[*] Shellcode is too long!");
    _exit(0);
  }

  ((unsigned char*)code+sizeof(header)-1)[size-1] = '\x01';
  for (int i=0; i 20) {
    puts("[*] Shellcode is too complex!");
    _exit(0);
  }

  puts("[*] Protecting system...");

  mprotect(code, 0x1000, 5);
  scmp_filter_ctx ctx;
  ctx = seccomp_init(SCMP_ACT_KILL);
  seccomp_rule_add(ctx, SCMP_ACT_ALLOW, SCMP_SYS(open), 0);
  seccomp_rule_add(ctx, SCMP_ACT_ALLOW, SCMP_SYS(read), 0);
  seccomp_rule_add(ctx, SCMP_ACT_ALLOW, SCMP_SYS(write), 0);
  seccomp_rule_add(ctx, SCMP_ACT_ALLOW, SCMP_SYS(fstat), 0);
  seccomp_rule_add(ctx, SCMP_ACT_ALLOW, SCMP_SYS(exit), 0);
  seccomp_rule_add(ctx, SCMP_ACT_ALLOW, SCMP_SYS(exit_group), 0);
  seccomp_load(ctx);

  puts("[*] Executing code...");

  code();
}
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `ImaginaryCTF/ImaginaryCTF-2023-Challenges`
- Path: `Pwn/lcode/challenge/vuln.c`
- Commit: `4a1b779026c3b69a71bef1c8c29eb2e9f8dbee7e`
- URL: https://github.com/ImaginaryCTF/ImaginaryCTF-2023-Challenges/blob/4a1b779026c3b69a71bef1c8c29eb2e9f8dbee7e/Pwn/lcode/challenge/vuln.c

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
