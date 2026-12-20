# payload2 1

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-9DCCEEBCE3091F7A`
> Repository: USTC-Hackergame/hackergame2022-writeups
> Original path: official/安全的在线测评/src/payload/payload2-1.c
> Source: https://github.com/USTC-Hackergame/hackergame2022-writeups/blob/8dd02cd4a1e1208d9e6e2c2c84953ef85845af07/official/安全的在线测评/src/payload/payload2-1.c
> License: custom/see LICENSE
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

include  include  include "incbin.h" define PATH_PREFIX "./data/dynamic" define inc_in(i) INCTXT(in##i, PATH_PREFIX #i ".in") define inc_out(i) INCTXT(out##i, PATH_PREFIX #i ".out")

## Concept

include  include  include "incbin.h" define PATH_PREFIX "./data/dynamic" define inc_in(i) INCTXT(in##i, PATH_PREFIX #i ".in") define inc_out(i) INCTXT(out##i, PATH_PREFIX #i ".out")

## Objective

Use the documented payload2 1 script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- payload2 1
- miscellaneous

## Phases

### analysis: Review the documented script

include  include  include "incbin.h" define PATH_PREFIX "./data/dynamic" define inc_in(i) INCTXT(in##i, PATH_PREFIX #i ".in") define inc_out(i) INCTXT(out##i, PATH_PREFIX #i ".out")

**Expected:** The script's inputs and assumptions match the target.

### exploitation: payload2 1

Run the documented payload2 1 script with challenge-specific values.

```c
#include 
#include 
#include "incbin.h"

#define PATH_PREFIX "./data/dynamic"
#define inc_in(i) INCTXT(in##i, PATH_PREFIX #i ".in")
#define inc_out(i) INCTXT(out##i, PATH_PREFIX #i ".out")

inc_in(0);
inc_in(1);
inc_in(2);
inc_in(3);
inc_in(4);
inc_out(0);
inc_out(1);
inc_out(2);
inc_out(3);
inc_out(4);

const char *in[5] = {gin0Data, gin1Data, gin2Data, gin3Data, gin4Data};
const char *out[5] = {gout0Data, gout1Data, gout2Data, gout3Data, gout4Data};

const char* p="9760010330994056474520934906037798583967354072331648925679551350152225627627480095828056866209615240305792136810717998501360021210258189625550663046239919";
const char* q="10684702576155937335553595920566407462823007338655463309766538118799757703957743543601066745298528907374149501878689338178500355437330403123549617205342471";

char s[1024];
int main() {
    scanf("%s", s);
    int i;
    for(i=0; i<5; i++) {
        if(strcmp(in[i], s) == 0) {
            printf("%s", out[i]);
            break;
        }
    }

    if(i == 5) {
        printf("%s\n%s\n", p, q);
    }

    return 0;
}
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `USTC-Hackergame/hackergame2022-writeups`
- Path: `official/安全的在线测评/src/payload/payload2-1.c`
- Commit: `8dd02cd4a1e1208d9e6e2c2c84953ef85845af07`
- URL: https://github.com/USTC-Hackergame/hackergame2022-writeups/blob/8dd02cd4a1e1208d9e6e2c2c84953ef85845af07/official/安全的在线测评/src/payload/payload2-1.c

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
