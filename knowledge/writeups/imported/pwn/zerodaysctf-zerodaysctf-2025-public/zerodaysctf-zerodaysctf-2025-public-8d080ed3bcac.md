# chall

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-E18341840468925E`
> Repository: ZeroDaysCTF/ZeroDaysCTF_2025_Public
> Original path: Warmup/Pwn/PwnVocation/dist/chall.c
> Source: https://github.com/ZeroDaysCTF/ZeroDaysCTF_2025_Public/blob/5cd356dda8f8fd43c467819821f199347cd6bb27/Warmup/Pwn/PwnVocation/dist/chall.c
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `format_string`
**Platform:** ZeroDaysCTF 2025 Public
**Difficulty:** 

## Description

include  include  include  include  include

## Concept

include  include  include  include  include

## Objective

Use the documented chall script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- chall
- binary_exploitation

## Tools

file

## Phases

### analysis: Review the documented script

include  include  include  include  include

**Expected:** The script's inputs and assumptions match the target.

### exploitation: chall

Run the documented chall script with challenge-specific values.

```c
#include 
#include 
#include 
#include 
#include 

void win() {
    FILE *file_ptr;
    char ch;
    file_ptr = fopen("flag.txt", "r");

    if (NULL == file_ptr) {
        printf("Error opening flag, contact an admin \n");
          exit(0);
    }
    while ((ch = fgetc(file_ptr)) != EOF) {
        printf("%c", ch);
    }
    fclose(file_ptr);
}

void vuln() {
    char buffer[32];
    
    printf("Deacon's first overflow!\n\n");
    printf("Buffer size: %lu bytes\n", sizeof(buffer));
    printf("You need to overwrite it with: %p\n", (void *)win);
    printf("(this is the \"win\" function)\n");
    printf("The goal is to overwrite RIP (the Instruction Pointer).\n");
    printf("To do this, you need to send enough data to:\n");
    printf("  1. Fill the buffer completely (%lu bytes)\n", sizeof(buffer));
    printf("  2. Overwrite the RBP (8 bytes)\n");
    printf("  3. Then add the address of the 'win' function shown above\n");
    printf("\nEnter your input: ");
    gets(buffer);

    printf("\nIf you see this message, your overwrite did not work.\n");
}

int main() {
    setbuf(stdout, NULL);
    vuln();
    return 0;
}
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `ZeroDaysCTF/ZeroDaysCTF_2025_Public`
- Path: `Warmup/Pwn/PwnVocation/dist/chall.c`
- Commit: `5cd356dda8f8fd43c467819821f199347cd6bb27`
- URL: https://github.com/ZeroDaysCTF/ZeroDaysCTF_2025_Public/blob/5cd356dda8f8fd43c467819821f199347cd6bb27/Warmup/Pwn/PwnVocation/dist/chall.c

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
