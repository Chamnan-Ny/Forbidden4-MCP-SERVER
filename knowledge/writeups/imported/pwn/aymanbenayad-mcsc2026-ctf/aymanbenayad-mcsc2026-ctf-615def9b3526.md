# triumph

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-8CED485D65A65C86`
> Repository: aymanbenayad/MCSC2026-CTF
> Original path: pwn/triumph/triumph.c
> Source: https://github.com/aymanbenayad/MCSC2026-CTF/blob/5aa8c46c6475c32779b0983423874246b7aa6ff8/pwn/triumph/triumph.c
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `mitigations`
**Platform:** MCSC 2026 CTF
**Difficulty:** 

## Description

include  include  include  include  include  include

## Concept

include  include  include  include  include  include

## Objective

Use the documented triumph script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- triumph
- binary_exploitation
- Docker

## Tools

file, docker

## Phases

### analysis: Review the documented script

include  include  include  include  include  include

**Expected:** The script's inputs and assumptions match the target.

### exploitation: triumph

Run the documented triumph script with challenge-specific values.

```c
#include 
#include 
#include 
#include 
#include 
#include 

char secret[8];

//gcc -Wno-implicit-function-declaration -fno-stack-protector -no-pie -z noexecstack triumph.c -o triumph 
//docker run --rm -it -v "$(pwd):/work" ubuntu:20.04 (cd work; apt update; apt install -y gcc;) for gcc-9 (new gcc doesn't add csu)

void init(void) {
    setvbuf(stdin,  NULL, _IONBF, 0);
    setvbuf(stdout, NULL, _IONBF, 0);
    setvbuf(stderr, NULL, _IONBF, 0);
}

void win(int arg1, long arg2, long arg3) {
    if(arg1 != 0x411ce80b || arg2 != 0x390b860bde023111 || arg3 != 0x3e6e714da268c0cc) {
        return;
    }
    long fixer = 0x731d83685a1775b0;
    long result = ((long)(unsigned int)arg1 ^ arg2 ^ arg3) ^ fixer;
    char filename[9];
    *(long*)filename = result;
    filename[8] = '\0';

    FILE *f = fopen(filename, "r");
    if (f == NULL) {
        perror("Error");
        exit(1);
    }

    char buffer[128];
    if (fgets(buffer, sizeof(buffer), f)) {
        printf("%s", buffer);
    }
    fclose(f);

    return;
}

void run_challenge() {
    char canary[8];
    memcpy(canary, secret, 8);

    char buf[64];
    printf("Remember, the winner takes it all: ");
    read(0, buf, 256);

    if (memcmp(canary, secret, 8) != 0) {
        printf("*** Stack Smashing Detected ***\n");
        exit(1);
    }
    else{
        printf("\n");
        return ;
    }
}

volatile sig_atomic_t alive = 1;

void sig_handler(int sig) {
    alive = 0;
}

int main() {
    init();

    signal(SIGINT, sig_handler);
    signal(SIGTERM, sig_handler);

    FILE *r = fopen("/dev/urandom", "r");
    if (!r) exit(1);
    fread(secret, 1, 8, r);
    fclose(r);

    while (alive) {
        printf("1 - Run\n");
        printf("2 - Quit\n");
        printf("> ");

        char buf[8];
        if (!fgets(buf, sizeof(buf), stdin)) break;

        int choice = atoi(buf);

        if (choice != 1) {
            printf("Bye!\n");
            break;
        }

        pid_t pid = fork();
        if (pid < 0) {
            perror("fork");
            exit(1);
        }

        if (pid == 0) {
            run_challenge();
            exit(0);
        } else {
            waitpid(pid, NULL, 0);
        }
    }

    return 0;
}
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `aymanbenayad/MCSC2026-CTF`
- Path: `pwn/triumph/triumph.c`
- Commit: `5aa8c46c6475c32779b0983423874246b7aa6ff8`
- URL: https://github.com/aymanbenayad/MCSC2026-CTF/blob/5aa8c46c6475c32779b0983423874246b7aa6ff8/pwn/triumph/triumph.c

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
