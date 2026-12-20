# threebodyproblem

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-167927812DB64B7E`
> Repository: aymanbenayad/MCSC2026-CTF
> Original path: pwn/Three_Body_Problem/threebodyproblem.c
> Source: https://github.com/aymanbenayad/MCSC2026-CTF/blob/5aa8c46c6475c32779b0983423874246b7aa6ff8/pwn/Three_Body_Problem/threebodyproblem.c
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `general`
**Platform:** MCSC 2026 CTF
**Difficulty:** 

## Description

docker build -t threebody .; \
docker run -dt --name builder threebody /bin/bash; \
docker cp builder:/home/ctf/threebodyproblem ./threebodyproblem; \
docker stop builder; \
docker rm builder

## Concept

docker build -t threebody .; \
docker run -dt --name builder threebody /bin/bash; \
docker cp builder:/home/ctf/threebodyproblem ./threebodyproblem; \
docker stop builder; \
docker rm builder

## Objective

Use the documented threebodyproblem script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- threebodyproblem
- binary_exploitation
- Docker

## Tools

docker

## Phases

### analysis: Review the documented script

docker build -t threebody .; \
docker run -dt --name builder threebody /bin/bash; \
docker cp builder:/home/ctf/threebodyproblem ./threebodyproblem; \
docker stop builder; \
docker rm builder

**Expected:** The script's inputs and assumptions match the target.

### exploitation: threebodyproblem

Run the documented threebodyproblem script with challenge-specific values.

```c
#include 
#include 
#include 

/* 
docker build -t threebody .; \
docker run -dt --name builder threebody /bin/bash; \
docker cp builder:/home/ctf/threebodyproblem ./threebodyproblem; \
docker stop builder; \
docker rm builder
*/

char *bodies[16];
int sizes[16];

void init_physics() {
    setvbuf(stdin, NULL, _IONBF, 0);
    setvbuf(stdout, NULL, _IONBF, 0);
    setvbuf(stderr, NULL, _IONBF, 0);
}

int read_int() {
    char buf[32];
    if (read(0, buf, 31)  0x100) {
        puts("Invalid mass.");
        return;
    }

    bodies[idx] = malloc(mass);
    sizes[idx] = mass;

    if (!bodies[idx]) {
        puts("Creation failed.");
        exit(1);
    }

    puts("Celestial body added to orbit.");
}

void update_momentum() {
    int idx;
    int input_len;
    int hypothetical_dark_matter_to_align_with_experience = 16;
    puts("Select Body ID: ");
    idx = read_int();

    if (idx = 16 || !bodies[idx]) {
        puts("Body not found.");
        return;
    }

    puts("Momentum Input Size:");
    input_len = read_int();

    if ( input_len > sizes[idx] + hypothetical_dark_matter_to_align_with_experience || input_len = 16 || !bodies[idx]) {
        puts("Body not found.");
        return;
    }

    memset(bodies[idx], 0, sizes[idx]);
    free(bodies[idx]);
    bodies[idx] = NULL;
    sizes[idx] = 0;
    
    puts("Body removed from system.");
}

void analyze_state() {
    int idx;

    puts("Select Body ID:");
    idx = read_int();

    if (idx = 16 || !bodies[idx]) {
        puts("Void.");
        return;
    }

    write(1, bodies[idx], sizes[idx]);
    puts("");
}

int main() {
    int choice;

    init_physics();

    while (1) {
        puts("=== N-Body Simulation System ===");
        puts("1. Add Celestial Body");
        puts("2. Update Momentum");
        puts("3. Remove Body");
        puts("4. Analyze State");
        printf("> ");

        choice = read_int();

        switch (choice) {
            case 1:
                create_body();
                break;
            case 2:
                update_momentum();
                break;
            case 3:
                destroy_body();
                break;
            case 4:
                analyze_state();
                break;
            default:
                puts("System shutdown.");
                exit(0);
        }
    }
}
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `aymanbenayad/MCSC2026-CTF`
- Path: `pwn/Three_Body_Problem/threebodyproblem.c`
- Commit: `5aa8c46c6475c32779b0983423874246b7aa6ff8`
- URL: https://github.com/aymanbenayad/MCSC2026-CTF/blob/5aa8c46c6475c32779b0983423874246b7aa6ff8/pwn/Three_Body_Problem/threebodyproblem.c

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
