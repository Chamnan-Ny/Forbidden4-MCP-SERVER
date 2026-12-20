# commons

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-69E347C0C7235ACB`
> Repository: USTC-Hackergame/hackergame2024-writeups
> Original path: players/yezhiyi9670/part-3/file-exchange/workspace/commons.c
> Source: https://github.com/USTC-Hackergame/hackergame2024-writeups/blob/deb6fa3f906e2d0e905f5de5b12757d89f54f812/players/yezhiyi9670/part-3/file-exchange/workspace/commons.c
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

include include include include "comm.h"

## Concept

include include include include "comm.h"

## Objective

Use the documented commons script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- commons
- miscellaneous

## Tools

file

## Phases

### analysis: Review the documented script

include include include include "comm.h"

**Expected:** The script's inputs and assumptions match the target.

### exploitation: commons

Run the documented commons script with challenge-specific values.

```c
#include
#include
#include
#include "comm.h"

char tempbuf[SIG_MSG_SIZE];

int get_file_size_1(const char *fileName) {
    if (fileName == NULL) {
        return 0;
    }
    
    struct stat statbuf;

    stat(fileName, &statbuf);
    
    int filesize = statbuf.st_size;

    return filesize;
}

void swap_bytes(char *x, char *y) {
    char z = *x;
    *x = *y;
    *y = z;
}

void reverse_file_truncating(const char *src, const char *dst, int lower_limit, bool appending) {
    FILE *fp_src = fopen(src, "rb+");
    FILE *fp_dst = NULL;
    if(appending) {
        fp_dst = fopen(dst, "a");
    } else {
        fp_dst = fopen(dst, "w");
    }
    int src_size = get_file_size_1(src);
    int prev_ptr = src_size;
    int curr_ptr = prev_ptr - SIG_MSG_SIZE;
    if(curr_ptr < lower_limit) {
        curr_ptr = lower_limit;
    }
    while(curr_ptr < prev_ptr) {
        fseek(fp_src, curr_ptr, SEEK_SET);
        int size = fread(tempbuf, 1, prev_ptr - curr_ptr, fp_src);
        for(int i = 0, j = size - 1; i < j; i++, j--) {
            swap_bytes(tempbuf + i, tempbuf + j);
        }
        fwrite(tempbuf, 1, prev_ptr - curr_ptr, fp_dst);

        ftruncate(fileno(fp_src), curr_ptr);
        prev_ptr = curr_ptr;
        curr_ptr = prev_ptr - SIG_MSG_SIZE;
        if(curr_ptr < lower_limit) {
            curr_ptr = lower_limit;
        }
    }
    fclose(fp_src);
    fclose(fp_dst);
}
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `USTC-Hackergame/hackergame2024-writeups`
- Path: `players/yezhiyi9670/part-3/file-exchange/workspace/commons.c`
- Commit: `deb6fa3f906e2d0e905f5de5b12757d89f54f812`
- URL: https://github.com/USTC-Hackergame/hackergame2024-writeups/blob/deb6fa3f906e2d0e905f5de5b12757d89f54f812/players/yezhiyi9670/part-3/file-exchange/workspace/commons.c

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
