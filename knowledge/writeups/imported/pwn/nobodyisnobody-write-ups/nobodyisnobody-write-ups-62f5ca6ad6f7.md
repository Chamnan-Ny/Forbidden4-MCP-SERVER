# counter

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-D74C02E757E6FA92`
> Repository: nobodyisnobody/write-ups
> Original path: GDG.Algiers.CTF.2022/pwn/Counter/counter.c
> Source: https://github.com/nobodyisnobody/write-ups/blob/b9cec85168dd73a9e9329b44420024c64f48b8c1/GDG.Algiers.CTF.2022/pwn/Counter/counter.c
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `general`
**Platform:** GDG.Algiers.CTF.2022
**Difficulty:** 

## Description

include  include  include  include  include  define NUM_BUF_SIZE 24 define STRTOUL_BASE 10

## Concept

include  include  include  include  include  define NUM_BUF_SIZE 24 define STRTOUL_BASE 10

## Objective

Use the documented counter script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- counter
- binary_exploitation

## Phases

### analysis: Review the documented script

include  include  include  include  include  define NUM_BUF_SIZE 24 define STRTOUL_BASE 10

**Expected:** The script's inputs and assumptions match the target.

### exploitation: counter

Run the documented counter script with challenge-specific values.

```c
#include 
#include 
#include 
#include 
#include 

#define NUM_BUF_SIZE 24
#define STRTOUL_BASE 10

void flag(void);

void disable_buffering(void);
void input_str(char *msg, char *str, size_t size);
unsigned long get_num(char *msg);

void flag(void) {
    system("cat flag.txt");
}

int main(int argc, char *argv[])
{
    unsigned char counter = 1;

    disable_buffering();

    while (true) {
        printf("Counter: %d\n", counter);
        puts("1) ++");
        puts("2) --");
        puts("3) Flag");
        puts("0) Exit");

        switch (get_num("Choice: ")) {
            case 1:
                counter++;
                break;
            case 2:
                if (counter > 1) {
                    counter--;
                }
                break;
            case 3:
                if (counter == 0) {
                    flag();
                } else {
                    puts("No.");
                }
                break;
            case 0:
                puts("Bye!");
            default:
                fprintf(stderr, "Invalid option\n");
                break;
        }

        putchar('\n');
    }

    return EXIT_SUCCESS;
}

void disable_buffering(void)
{
    setbuf(stdin, NULL);
    setbuf(stdout, NULL);
    setbuf(stderr, NULL);
}

void input_str(char *msg, char *str, size_t size)
{
    ssize_t num_bytes;

    fputs(msg, stdout);
    num_bytes = read(STDIN_FILENO, str, size - 1);
    if (num_bytes == -1) {
        perror("read");
        exit(EXIT_FAILURE);
    } else {
        str[num_bytes] = '\0';
    }

    return;
}

unsigned long get_num(char *msg)
{
    char str[NUM_BUF_SIZE] = { '\0' };
    char *endptr = NULL;
    unsigned long num;

    input_str(msg, str, NUM_BUF_SIZE);
    num = strtoul(str, &endptr, STRTOUL_BASE);
    if (errno == ERANGE) {
        perror("strtoul");
        exit(EXIT_FAILURE);
    }

    return num;
}
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `nobodyisnobody/write-ups`
- Path: `GDG.Algiers.CTF.2022/pwn/Counter/counter.c`
- Commit: `b9cec85168dd73a9e9329b44420024c64f48b8c1`
- URL: https://github.com/nobodyisnobody/write-ups/blob/b9cec85168dd73a9e9329b44420024c64f48b8c1/GDG.Algiers.CTF.2022/pwn/Counter/counter.c

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
