# printf

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-28883F23E3A31E0B`
> Repository: ImaginaryCTF/ImaginaryCTF-2024-Challenges
> Original path: Reversing/printf/challenge/printf.c
> Source: https://github.com/ImaginaryCTF/ImaginaryCTF-2024-Challenges/blob/21ea0e040638b953f5cc0efca1d900024899a7bc/Reversing/printf/challenge/printf.c
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** ImaginaryCTF 2024 Challenges
**Difficulty:** 

## Description

void debug(long trash, long* arg) {
  unsigned long reg;
  asm ( "bsr %1, %0\n"
      : "=r"(reg)
      : "r" ((arg[1] & 0xff00000000) >> 32)
  );
  printf("%p %p %p\n", arg[0], arg[1], reg);
  printf("%p %p %p %p %p %p %p %p\n", regs[0], regs[1], regs[2], regs[3], regs[4], regs[5], regs[6], regs[7]);
}

## Concept

void debug(long trash, long* arg) {
  unsigned long reg;
  asm ( "bsr %1, %0\n"
      : "=r"(reg)
      : "r" ((arg[1] & 0xff00000000) >> 32)
  );
  printf("%p %p %p\n", arg[0], arg[1], reg);
  printf("%p %p %p %p %p %p %p %p\n", regs[0], regs[1], regs[2], regs[3], regs[4], regs[5], regs[6], regs[7]);
}

## Objective

Use the documented printf script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- printf
- reverse_engineering

## Phases

### analysis: Review the documented script

void debug(long trash, long* arg) {
  unsigned long reg;
  asm ( "bsr %1, %0\n"
      : "=r"(reg)
      : "r" ((arg[1] & 0xff00000000) >> 32)
  );
  printf("%p %p %p\n", arg[0], arg[1], reg);
  printf("%p %p %p %p %p %p %p %p\n", regs[0], regs[1], regs[2], regs[3], regs[4], regs[5], regs[6], regs[7]);
}

**Expected:** The script's inputs and assumptions match the target.

### exploitation: printf

Run the documented printf script with challenge-specific values.

```c
#include 
#include 

long stack[1024];
int sp = 0;
long regs[8];
unsigned long buf[0x200];

int func() {
  return 1 ;
}

void inp() {
  stack[++sp] = getchar();
}

void pr() {
  putchar(stack[sp]);
}

int pushi(long trash, long* arg) {
  stack[++sp] = arg[0];
  return 1;
}

int pushr(long trash, long* arg) {
  unsigned long reg;
  asm ( "bsr %1, %0\n"
      : "=r"(reg)
      : "r" ((arg[1] & 0xff00000000) >> 32)
  );
  stack[++sp] = regs[reg];
  return 1;
}

int pop(long trash, long* arg) {
  unsigned long reg;
  asm ( "bsr %1, %0\n"
      : "=r"(reg)
      : "r" ((arg[1] & 0xff00000000) >> 32)
  );
  regs[reg] = stack[sp--];
  return 1;
}

int add(long trash, long* arg) {
  unsigned long reg;
  asm ( "bsr %1, %0\n"
      : "=r"(reg)
      : "r" ((arg[1] & 0xff00000000) >> 32)
  );
  regs[reg] = stack[sp] + stack[sp-1];
  return 1;
}

int sub(long trash, long* arg) {
  unsigned long reg;
  asm ( "bsr %1, %0\n"
      : "=r"(reg)
      : "r" ((arg[1] & 0xff00000000) >> 32)
  );
  regs[reg] = stack[sp] - stack[sp-1];
  return 1;
}

int mul(long trash, long* arg) {
  unsigned long reg;
  asm ( "bsr %1, %0\n"
      : "=r"(reg)
      : "r" ((arg[1] & 0xff00000000) >> 32)
  );
  regs[reg] = stack[sp] * stack[sp-1];
  return 1;
}

int idiv(long trash, long* arg) {
  unsigned long reg;
  asm ( "bsr %1, %0\n"
      : "=r"(reg)
      : "r" ((arg[1] & 0xff00000000) >> 32)
  );
  regs[reg] = stack[sp] / stack[sp-1];
  return 1;
}

int mod(long trash, long* arg) {
  unsigned long reg;
  asm ( "bsr %1, %0\n"
      : "=r"(reg)
      : "r" ((arg[1] & 0xff00000000) >> 32)
  );
  regs[reg] = stack[sp] % stack[sp-1];
  return 1;
}

int xor(long trash, long* arg) {
  unsigned long reg;
  asm ( "bsr %1, %0\n"
      : "=r"(reg)
      : "r" ((arg[1] & 0xff00000000) >> 32)
  );
  regs[reg] = stack[sp] ^ stack[sp-1];
  return 1;
}

int ex(long trash, long* arg) {
  if (regs[0] != 0)
    _exit(0);
  return 1;
}

/*
void debug(long trash, long* arg) {
  unsigned long reg;
  asm ( "bsr %1, %0\n"
      : "=r"(reg)
      : "r" ((arg[1] & 0xff00000000) >> 32)
  );
  printf("%p %p %p\n", arg[0], arg[1], reg);
  printf("%p %p %p %p %p %p %p %p\n", regs[0], regs[1], regs[2], regs[3], regs[4], regs[5], regs[6], regs[7]);
}
*/

void __attribute__ ((constructor)) init() {
  // i have no idea why it works this way.
  buf[320] = (unsigned long) &inp;
  buf[321] = (unsigned long) &inp;
  buf[322] = (unsigned long) &pr;
  buf[324] = (unsigned long) &pop;
  buf[325] = (unsigned long) &pop;
  buf[326] = (unsigned long) &add;
  buf[327] = (unsigned long) &sub;
  buf[328] = (unsigned long) &mul;
  buf[329] = (unsigned long) &idiv;
  buf[330] = (unsigned long) &mod;
  buf[331] = (unsigned long) &xor;
  buf[333] = (unsigned long) &pushi;
  buf[334] = (unsigned long) &pushr;
  buf[344] = (unsigned long) &ex;
  buf[320-255] = (unsigned long) &func;
  buf[321-255] = (unsigned long) &func;
  buf[324-255] = (unsigned long) &func;
  buf[325-255] = (unsigned long) &func;
  buf[326-255] = (unsigned long) &func;
  buf[327-255] = (unsigned long) &func;
  buf[328-255] = (unsigned long) &func;
  buf[329-255] = (unsigned long) &func;
  buf[330-255] = (unsigned long) &func;
  buf[333-255] = (unsigned long) &func;
  buf[334-255] = (unsigned long) &func;
  buf[344-255] = (unsigned long) &func;

  unsigned long * arginfo = (unsigned long*)((unsigned char*)&printf + 0x1ba140);
  unsigned long * function = (unsigned long*)((unsigned char*)&printf + 0x1bb258);
  *arginfo = buf;
  *function = (unsigned long*)(((unsigned char*)buf)+0x800);
}

int main() {
/*
  register_printf_specifier('A', inp, func);
  register_printf_specifier('B', pr, func);
  register_printf_specifier('M', pushi, func);
  register_printf_specifier('N', pushr, func);
  register_printf_specifier('E', pop, func);
  register_printf_specifier('F', add, func);
  register_printf_specifier('G', sub, func);
  register_printf_specifier('H', mul, func);
  register_printf_specifier('I', idiv, func);
  register_printf_specifier('J', mod, func);
  register_printf_specifier('K', xor, func);
  register_printf_specifier('X', ex, func);
//  register_printf_specifier('?', debug, func);
*/
  printf("
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `ImaginaryCTF/ImaginaryCTF-2024-Challenges`
- Path: `Reversing/printf/challenge/printf.c`
- Commit: `21ea0e040638b953f5cc0efca1d900024899a7bc`
- URL: https://github.com/ImaginaryCTF/ImaginaryCTF-2024-Challenges/blob/21ea0e040638b953f5cc0efca1d900024899a7bc/Reversing/printf/challenge/printf.c

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
