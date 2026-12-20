# pwn

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-6BD766F78EB865A1`
> Repository: XDSEC/miniLCTF_2026
> Original path: Challenges/pwn/newletter/pwn.c
> Source: https://github.com/XDSEC/miniLCTF_2026/blob/9982ed2b9bae0d1808f1735c46ec65df9c0409a6/Challenges/pwn/newletter/pwn.c
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `general`
**Platform:** MiniLCTF 2026
**Difficulty:** 

## Description

include  include  include  include  include  include  include

## Concept

include  include  include  include  include  include  include

## Objective

Use the documented pwn script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- pwn
- binary_exploitation

## Phases

### analysis: Review the documented script

include  include  include  include  include  include  include

**Expected:** The script's inputs and assumptions match the target.

### exploitation: pwn

Run the documented pwn script with challenge-specific values.

```c
#include 
#include 
#include 
#include 
#include 
#include 
#include 

typedef struct {
    char *ptr;
    size_t size;
} heap_chunk;

heap_chunk chunk[10];
size_t last_size;
char auth[8];

void init()
{
    setbuf(stdin, 0);
    setbuf(stdout, 0);
    setbuf(stderr, 0);
    strcpy(auth, "user");
}

void sort_chunk()
{
    int i;
    int j;
    heap_chunk tmp;

    for (i = 0; i > ");
    scanf("%d", &idx);
    getchar();
    if (idx = 10)
    {
        puts("Invalid idx!");
        return;
    }

    printf("size >> ");
    scanf("%zu", &size);
    getchar();
    if (size  0x8000)
    {
        puts("Invalid size!");
        return;
    }
    if (size > ");
    fgets(chunk[idx].ptr, size, stdin);
}

void delete()
{
    int idx;

    printf("idx >> ");
    scanf("%d", &idx);
    getchar();
    if (idx = 10)
    {
        puts("Invalid idx!");
        return;
    }

    if (chunk[idx].ptr != NULL && chunk[idx].size && chunk[idx].size > ");
    scanf("%d", &idx);
    getchar();
    if (idx = 10)
    {
        puts("Invalid idx!");
        return;
    }
    if (chunk[idx].ptr == NULL)
    {
        puts("No such letter!");
        return ;
    }

    size = calc_usable_size(chunk[idx].size);
    printf("content >> ");
    fgets(chunk[idx].ptr, size, stdin);
}

void show()
{
    int idx;

    printf("idx >> ");
    scanf("%d", &idx);
    getchar();
    if (idx = 10)
    {
        puts("Invalid idx!");
        return;
    }
    if (chunk[idx].ptr == NULL)
    {
        puts("No such letter!");
        return ;
    }
    printf("%s", chunk[idx].ptr);
}

void move()
{
    int idx1;
    int idx2;
    char *ptr;
    int ret;
    size_t size;

    if (strcmp(auth, "rf"))
    {
        exit(0);
    }

    printf("idx1 >> ");
    scanf("%d", &idx1);
    getchar();
    printf("idx2 >> ");
    scanf("%d", &idx2);
    getchar();
    if (idx1 = 10 || idx2 = 10)
    {
        puts("Invalid idx!");
        return;
    }
    if (chunk[idx1].ptr == NULL)
    {
        puts("No such letter!");
        return;
    }

    chunk[idx2] = chunk[idx1];
    size = malloc_usable_size(chunk[idx1].ptr);
    ptr = malloc(size);

    ret = snprintf(ptr, size, "%s", chunk[idx1].ptr);
    if (ret == 0)
    {
        puts("move failed!");
        return;
    }

    chunk[idx2].ptr = ptr;
    chunk[idx1].ptr = NULL;
    chunk[idx1].size = 0;
}

int main()
{
    init();
    int choice;
    char ch;
    while (1)
    {
        puts("--- New letter System ---");
        puts("1. Add a letter");
        puts("2. Delete a letter");
        puts("3. Edit the letter");
        puts("4. Show the letter");
        puts("5. Sort letters");
        puts("6. Exit");
        printf("Choice >> ");
        scanf("%d",&choice);
        ch=getchar();
        switch (choice)
        {
            case 1:
                add();
                break;
            case 2:
                delete();
                break;
            case 3:
                edit();
                break;
            case 4:
                show();
                break;
            case 5:
                sort_chunk();
                break;
            case 6:
                puts("Bye!");
                exit(0);
            case 7:
                move();
                break;
            default:
                puts("Invalid choice!");
                break;
        }
    }
}
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `XDSEC/miniLCTF_2026`
- Path: `Challenges/pwn/newletter/pwn.c`
- Commit: `9982ed2b9bae0d1808f1735c46ec65df9c0409a6`
- URL: https://github.com/XDSEC/miniLCTF_2026/blob/9982ed2b9bae0d1808f1735c46ec65df9c0409a6/Challenges/pwn/newletter/pwn.c

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
