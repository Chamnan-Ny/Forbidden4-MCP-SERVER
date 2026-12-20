# babyrev

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-5A2837903FCD5B9A`
> Repository: 0xbugpwn/battleCTF-2023
> Original path: Prequal/Reverse/babyrev/source/babyrev.c
> Source: https://github.com/0xbugpwn/battleCTF-2023/blob/9d70fd903f14ab4a32e3cf4852dc5638cfb2d164/Prequal/Reverse/babyrev/source/babyrev.c
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** BattleCTF 2023
**Difficulty:** 

## Description

include  include  include  include  define KEY 15 define HOME "<REDACTED_FLAG>\n"

## Concept

include  include  include  include  define KEY 15 define HOME "<REDACTED_FLAG>\n"

## Objective

Use the documented babyrev script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- babyrev
- reverse_engineering

## Phases

### analysis: Review the documented script

include  include  include  include  define KEY 15 define HOME "<REDACTED_FLAG>\n"

**Expected:** The script's inputs and assumptions match the target.

### exploitation: babyrev

Run the documented babyrev script with challenge-specific values.

```c
#include 
#include 
#include 
#include 

#define KEY 15
#define HOME "<REDACTED_FLAG>\n"
__attribute__((section(".hidden"))) char BANKAI[] = HOME;

void encrypt(char* message, int key) {
    int length = strlen(message);
    for (int i = 0; i < length; i++) {
        char currentChar = message[i];
        if (isalpha(currentChar)) {
            if (islower(currentChar)) {
                message[i] = ((currentChar - 'a' + key) % 26) + 'a';
            } else {
                message[i] = ((currentChar - 'A' + key) % 26) + 'A';
            }
        }
    }
}

int main()
{
    char invitecode[100];
    puts("Welcome to battleCTF invite code verification portal.");
    printf("Enter your invite code to verify: ");
    fgets(invitecode, 100, stdin);
    encrypt(invitecode,KEY);
    if(!strcmp(invitecode, BANKAI))
		puts("Valid code... !");
    else
    	puts("Invalid code...!");

    return 0;
}
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `0xbugpwn/battleCTF-2023`
- Path: `Prequal/Reverse/babyrev/source/babyrev.c`
- Commit: `9d70fd903f14ab4a32e3cf4852dc5638cfb2d164`
- URL: https://github.com/0xbugpwn/battleCTF-2023/blob/9d70fd903f14ab4a32e3cf4852dc5638cfb2d164/Prequal/Reverse/babyrev/source/babyrev.c

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
