# sass

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-6DA0EFAC3B137276`
> Repository: pwning/plaidctf2014
> Original path: pwnables/sass/sass.c
> Source: https://github.com/pwning/plaidctf2014/blob/1bf225f52a6501dac74044b176df39538de34c43/pwnables/sass/sass.c
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** PlaidCTF 2014
**Difficulty:** 

## Description

define _BSD_SOURCE 1 include  include  include  include  include  include

## Concept

define _BSD_SOURCE 1 include  include  include  include  include  include

## Objective

Use the documented sass script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- sass
- miscellaneous

## Phases

### analysis: Review the documented script

define _BSD_SOURCE 1 include  include  include  include  include  include

**Expected:** The script's inputs and assumptions match the target.

### exploitation: sass

Run the documented sass script with challenge-specific values.

```c
#define _BSD_SOURCE 1
#include 
#include 
#include 
#include 
#include 
#include 

int compar(const void *a, const void *b) {
    intptr_t x = *(intptr_t*)a;
    intptr_t y = *(intptr_t*)b;
    if(x > y) return 1;
    if(x  0);
        for(ssize_t i = 0; i < bytesread; i++) {
            switch(buffer[i]) {
                case '-':
                    shouldNegate = true;
                    break;
                case '0': case '1': case '2': case '3': case '4': case '5': case '6': case '7': case '8': case '9':
                    accu *= hexDigits ? 16 : 10;
                    accu += buffer[i] - '0';
                    break;
                case 'A': case 'B': case 'C': case 'D': case 'E': case 'F':
                    accu *= 16;
                    accu += buffer[i] - 'A' + 10;
                    break;
                case 'a': case 'b': case 'c': case 'd': case 'e': case 'f':
                    accu *= 16;
                    accu += buffer[i] - 'a' + 10;
                    break;
                case 'x':
                    hexDigits = true;
                    break;
                case '\n':
                    if(prevNewline) return count;
                    else prevNewline = true;
                    // Fall through
                case ' ':
                case '\t':
                    hexDigits = false;
                    numbers[count] += shouldNegate ? -accu : accu;
                    accu = 0;
                    count++;
                    break;
                default:
                    assert(!"Bad input.");
            }
            if(buffer[i] != '\n') prevNewline = false;
        }
    }
}

int main(int argc, char *argv[]) {
    alarm(60);
    setlinebuf(stdout);

    intptr_t numbers[32] = {0};
    puts("Sorting as a service!");
    puts("Enter your numbers:");
    size_t n = read_numbers(numbers);
    puts("Sorting...");
    qsort(numbers, n, sizeof(*numbers), compar);
    puts("OK, here you are:");
    for(size_t i = 0; i < n; i++)
        printf("0x%0*lx\n", 2*(int)sizeof(*numbers), numbers[i]);
    puts("Thank you, come again!");
    return 0;
}
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `pwning/plaidctf2014`
- Path: `pwnables/sass/sass.c`
- Commit: `1bf225f52a6501dac74044b176df39538de34c43`
- URL: https://github.com/pwning/plaidctf2014/blob/1bf225f52a6501dac74044b176df39538de34c43/pwnables/sass/sass.c

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
