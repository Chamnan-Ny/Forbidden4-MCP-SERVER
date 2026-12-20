# wrong signal

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-12883B15A376A44F`
> Repository: downunderctf/Challenges_2023_Public
> Original path: rev/wrong-signal/src/wrong-signal.c
> Source: https://github.com/downunderctf/Challenges_2023_Public/blob/b48f83db2984bc7fa2ec7879a32d7efb1be8d333/rev/wrong-signal/src/wrong-signal.c
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** Challenges 2023 Public
**Difficulty:** 

## Description

include  include  include  include  include  define FLAG_SZ 16

## Concept

include  include  include  include  include  define FLAG_SZ 16

## Objective

Use the documented wrong signal script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- wrong signal
- reverse_engineering

## Phases

### analysis: Review the documented script

include  include  include  include  include  define FLAG_SZ 16

**Expected:** The script's inputs and assumptions match the target.

### exploitation: wrong signal

Run the documented wrong signal script with challenge-specific values.

```c
#include 
#include 
#include 
#include 
#include 

#define FLAG_SZ 16

void oops(int sig)
{
    puts("Wrong!");
    _exit(0);
}

char mangle_buf[FLAG_SZ] = {0xc2, 0xea, 0x96, 0xb6, 0xc, 0x9c, 0x92, 0xe5, 0x72, 0xff, 0xe9, 0x3d, 0x11, 0x54, 0xc1, 0x9f};

int main(void) {
    // Handle SIGSEGV
    struct sigaction sa;
    memset (&sa, '\0', sizeof(sa));
    sa.sa_sigaction = &oops;
    sa.sa_flags = SA_SIGINFO;
    sigaction(SIGSEGV, &sa, NULL);

    char input_buf[FLAG_SZ];

    // Read input
    puts("Enter the password:");
    read(0, input_buf, FLAG_SZ);

    // Do magic
    unsigned char *start = (unsigned char *) 0x13386000;

    for (int i = 0; i > (i % 4 * 2)) & 0x3;
        switch(dir) {
            case 0: 
                start -= 0x1000 * 21;
                break;
            case 1:
                start -= 0x1000 *  1;
                break;
            case 2:
                start += 0x1000 *  1;
                break;
            case 3:
                start += 0x1000 * 21;
                break;
        }
        volatile unsigned char q = *start;
    }

    if (start == (unsigned char *) 0x13398000) {
        puts("Well done! Wrap that in <REDACTED_FLAG>");
    }
    else {
        oops(0);
    }
    
    return 0;
}
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `downunderctf/Challenges_2023_Public`
- Path: `rev/wrong-signal/src/wrong-signal.c`
- Commit: `b48f83db2984bc7fa2ec7879a32d7efb1be8d333`
- URL: https://github.com/downunderctf/Challenges_2023_Public/blob/b48f83db2984bc7fa2ec7879a32d7efb1be8d333/rev/wrong-signal/src/wrong-signal.c

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
