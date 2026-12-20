# runic cat

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-5048922D097F091A`
> Repository: bysmaks/OzonCTF-2026
> Original path: pwn/runic_cat/src/runic_cat.c
> Source: https://github.com/bysmaks/OzonCTF-2026/blob/22aac9853fdfd7b15458e4305df45b106a5b70d4/pwn/runic_cat/src/runic_cat.c
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `general`
**Platform:** OzonCTF 2026
**Difficulty:** 

## Description

define _GNU_SOURCE include  include  include  include

## Concept

define _GNU_SOURCE include  include  include  include

## Objective

Use the documented runic cat script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- runic cat
- binary_exploitation

## Phases

### analysis: Review the documented script

define _GNU_SOURCE include  include  include  include

**Expected:** The script's inputs and assumptions match the target.

### exploitation: runic cat

Run the documented runic cat script with challenge-specific values.

```c
#define _GNU_SOURCE
#include 
#include 
#include 
#include 

__attribute__((aligned(4096)))
char cat_msg[4096] =
"I can't understand this, i am just a playful magic cat\x00\x00\x00";

__attribute__((aligned(4096)))
char inp_buf[4096];

void secret_invoke(char *cat_ptr) {
    system(cat_ptr);
}

struct state {
    char rune_buf[32];
    int read_len;
    char *cat_ptr;
};

void play() {
    struct state st;
    st.read_len = 33;
    st.cat_ptr = cat_msg;

    while (1) {
        puts("\n=== Runic Cat ===");
        puts("1) Show rune");
        puts("2) Draw rune");
        puts("3) Exit");
        printf("> ");

        int choice = 0;
        scanf("%d", &choice);
        getchar();

        if (choice == 1) {

            puts("The wise cat has drawn your rune, behold it:");
            printf(st.rune_buf);
            puts("");

        } else if (choice == 2) {

            puts("Draw your rune:");
            ssize_t n = read(0, inp_buf, st.read_len);

            for (int i = 0; i = '0' && c <= '9'))) {

                    puts("Oh no... This is some forbidden magic sign. Begone, foul spirit!");
                    exit(0);
                }
                st.rune_buf[i] = c;
            }

        } else if (choice == 3) {
            exit(0);

        } else if (choice == 4) {
            puts("You whispered a secret in cat's little ear...");
            secret_invoke(st.cat_ptr);
            puts(st.cat_ptr);
        } else {
            puts("Unknown magic...");
        }
    }
}

int main() {
    setvbuf(stdout, NULL, _IONBF, 0);
    setvbuf(stdin, NULL, _IONBF, 0);
    play();
}
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `bysmaks/OzonCTF-2026`
- Path: `pwn/runic_cat/src/runic_cat.c`
- Commit: `22aac9853fdfd7b15458e4305df45b106a5b70d4`
- URL: https://github.com/bysmaks/OzonCTF-2026/blob/22aac9853fdfd7b15458e4305df45b106a5b70d4/pwn/runic_cat/src/runic_cat.c

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
