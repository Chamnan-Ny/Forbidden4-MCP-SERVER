# library simulator

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-FDFF298FE02B7520`
> Repository: BreizhCTF/breizhctf-2025
> Original path: pwn/library-simulator/src/library_simulator.c
> Source: https://github.com/BreizhCTF/breizhctf-2025/blob/a01a4f3b2a3c6df7f89a9176078272046fc1e118/pwn/library-simulator/src/library_simulator.c
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `general`
**Platform:** Breizhctf 2025
**Difficulty:** 

## Description

librairie
 *
 *
 * https://tenor.com/view/monster-librarian-library-gif-25590673

## Concept

librairie
 *
 *
 * https://tenor.com/view/monster-librarian-library-gif-25590673

## Objective

Use the documented library simulator script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- library simulator
- binary_exploitation

## Phases

### analysis: Review the documented script

librairie
 *
 *
 * https://tenor.com/view/monster-librarian-library-gif-25590673

**Expected:** The script's inputs and assumptions match the target.

### exploitation: library simulator

Run the documented library simulator script with challenge-specific values.

```c
/* librairie
 *
 *
 * https://tenor.com/view/monster-librarian-library-gif-25590673
 */

#include 
#include 
#include 
#include 

#define MAX_BOOKS 16

char *books[MAX_BOOKS] = {
    "La cabane magique",
    "La ferme des animaux",
};

int stock[MAX_BOOKS] = {
    2,
    1,
};

int get_book_idx(char *title) {
    for (int i = 0; i  ");

        choice = getchar();
        while (getchar() != '\n') {}

        switch (choice) {
            case 'b':
                printf("Title length: ");

                scanf("%d", &size);
                getchar();

                if (size >= sizeof(title)) {
                    puts("The title is too long");
                } else {
                    printf("Title: ");
                    read_input(title, size-1);
                    borrow_book(title);
                }

                break;

            case 'r':
                printf("Title length: ");

                scanf("%d", &size);
                getchar();

                if (size >= sizeof(title)) {
                    puts("The title is too long");
                } else {
                    printf("Title: ");
                    read_input(title, size-1);
                    return_book(title);
                }

                break;

            case 'R':
                printf("Reading...");
                sleep(3);
                break;

            case 'q':
                end = 1;
                break;
            
            default:
                break;
        }
    }

    return EXIT_SUCCESS;
}
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `BreizhCTF/breizhctf-2025`
- Path: `pwn/library-simulator/src/library_simulator.c`
- Commit: `a01a4f3b2a3c6df7f89a9176078272046fc1e118`
- URL: https://github.com/BreizhCTF/breizhctf-2025/blob/a01a4f3b2a3c6df7f89a9176078272046fc1e118/pwn/library-simulator/src/library_simulator.c

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
