# lcasm

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-4D090B7789712E03`
> Repository: ImaginaryCTF/ImaginaryCTF-2024-Challenges
> Original path: Crypto/lcasm/challenge/lcasm.c
> Source: https://github.com/ImaginaryCTF/ImaginaryCTF-2024-Challenges/blob/21ea0e040638b953f5cc0efca1d900024899a7bc/Crypto/lcasm/challenge/lcasm.c
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** ImaginaryCTF 2024 Challenges
**Difficulty:** 

## Description

include  include  include  include  include  include  include  include  include

## Concept

include  include  include  include  include  include  include  include  include

## Objective

Use the documented lcasm script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- lcasm
- crypto

## Phases

### analysis: Review the documented script

include  include  include  include  include  include  include  include  include

**Expected:** The script's inputs and assumptions match the target.

### exploitation: lcasm

Run the documented lcasm script with challenge-specific values.

```c
#include 
#include 
#include 
#include 
#include 
#include 
#include 
#include 
#include 

unsigned long readint(char* prompt) {
  unsigned long out;
  printf("%s", prompt);
  scanf("%lu%*c", &out);
  return out;
}

unsigned long mult(unsigned long long a, unsigned long long b, unsigned long long m) {
  __uint128_t r = (__uint128_t)a * b;
  r = r % m;
  return (unsigned long) r;
}

int main() {
    unsigned long * sc;
    unsigned long x, a, c, m;

    setbuf(stdin, NULL);
    setbuf(stdout, NULL);

    sc = mmap(0, 0x1000, 7, MAP_ANONYMOUS | MAP_SHARED, 0, 0);

    x = readint("x> ");
    a = readint("a> ");
    c = readint("c> ");
    m = readint("m> ");

    for (int i=0; i<0x10; i++) {
      x = (mult(a,x,m) + c) % m;
      sc[i] = (unsigned long) x;
    }

    mprotect(sc, 0x1000, 5);
    ((void (*)()) sc)();
}
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `ImaginaryCTF/ImaginaryCTF-2024-Challenges`
- Path: `Crypto/lcasm/challenge/lcasm.c`
- Commit: `21ea0e040638b953f5cc0efca1d900024899a7bc`
- URL: https://github.com/ImaginaryCTF/ImaginaryCTF-2024-Challenges/blob/21ea0e040638b953f5cc0efca1d900024899a7bc/Crypto/lcasm/challenge/lcasm.c

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
