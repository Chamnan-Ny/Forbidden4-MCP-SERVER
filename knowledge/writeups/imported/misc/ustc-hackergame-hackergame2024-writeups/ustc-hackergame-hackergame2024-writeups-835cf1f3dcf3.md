# cet bypass

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-A8B1086715D7D15F`
> Repository: USTC-Hackergame/hackergame2024-writeups
> Original path: official/新生赛上的零解题/src/cet-bypass.c
> Source: https://github.com/USTC-Hackergame/hackergame2024-writeups/blob/deb6fa3f906e2d0e905f5de5b12757d89f54f812/official/新生赛上的零解题/src/cet-bypass.c
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

while (getchar() != '\n' && getchar() != EOF)

## Concept

while (getchar() != '\n' && getchar() != EOF)

## Objective

Use the documented cet bypass script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- cet bypass
- miscellaneous

## Tools

file

## Phases

### analysis: Review the documented script

while (getchar() != '\n' && getchar() != EOF)

**Expected:** The script's inputs and assumptions match the target.

### exploitation: cet bypass

Run the documented cet bypass script with challenge-specific values.

```c
// Compiled with:
//      g++ -no-pie -Wl,-z,relro,-z,now ./chall2.c -o ./chall2
// Compiled in ubuntu:24.04

#include 
#include 
#include 
#include 
#include 
#include 
#define PATH_MAX 0x100

const char *blacklist[] = {"/flag", "/flag1", "/flag2"};
size_t blacklist_size = sizeof(blacklist) / sizeof(blacklist[0]);

void setup() {
    setvbuf(stdin, 0LL, 2, 0LL);
    setvbuf(stdout, 0LL, 2, 0LL);
    setvbuf(stderr, 0LL, 2, 0LL);
}

int is_forbidden(const char *path) {
    for (size_t i = 0; i  0) {
        fwrite(buffer, 1, bytes_read, stdout);
    }

    if (bytes_read == -1) {
        exit(-1);
    }

    close(fd);
}

void gift2() {
    size_t addr, data;

    printf("\tEnter the address: ");
    scanf("%lu", &addr);
    printf("\tEnter the data: ");
    scanf("%lu", &data);
    *(char *)addr = data;
}

void vuln(char *win_buf) {
    size_t buf[2];
    strcpy(win_buf, "Good game.");

    for (int i = 0; i < 0x100 / sizeof(size_t); i++) {

        scanf("%lu", &(buf[i]));
        /* while (getchar() != '\n' && getchar() != EOF) */
        /*     ; */
        /* i--; */

        if (buf[i] == 0x31337) {
            puts("Gift 1 - Load a file.");
            gift1();
            puts("Gift 2 - Change 1 byte wherever you want.");
            gift2();

            throw win_buf;
        }
    }
}

void banner() {
    try {

        // clang-format off
        puts("   ,--,                                                ");
        puts(",---.'|                                  ,--.          ");
        puts("|   | :                  ,----..     ,--/  /|          ");
        puts(":   : |            ,--, /   /   \\ ,---,': / '    ,---, ");
        puts("|   ' :          ,'_ /||   :     ::   : '/ /    /_ ./| ");
        puts(";   ; '     .--. |  | :.   |  ;. /|   '   ,---, |  ' : ");
        puts("'   | |__ ,'_ /| :  . |.   ; /--` '   |  /___/ \\.  : | ");
        puts("|   | :.'||  ' | |  . .;   | ;    |   ;  ;.  \\  \\ ,' ' ");
        puts("'   :    ;|  | ' |  | ||   : |    :   '   \\\\  ;  `  ,' ");
        puts("|   |  ./ :  | | :  ' ;.   | '___ |   |    '\\  \\    '  ");
        puts(";   : ;   |  ; ' |  | ''   ; : .'|'   : |.  \\'  \\   |  ");
        puts("|   ,/    :  | : ;  ; |'   | '/  :|   | '_\\.' \\  ;  ;  ");
        puts("'---'     '  :  `--'   \\   :    / '   : |      :  \\  \\ ");
        puts("          :  ,      .-./\\   \\ .'  ;   |,'       \\  ' ; ");
        puts("           `--`----'     `---`    '---'          `--`  ");
        puts("                                                       ");

        puts("\t                                                                            ");
        puts("\t         ,--.                        ____                                   ");
        puts("\t       ,--.'|                      ,'  , `.    ,---,.     ,---,.,-.----.    ");
        puts("\t   ,--,:  : |         ,--,      ,-+-,.' _ |  ,'  .'  \\  ,'  .' |\\    /  \\   ");
        puts("\t,`--.'`|  ' :       ,'_ /|   ,-+-. ;   , ||,---.' .' |,---.'   |;   :    \\  ");
        puts("\t|   :  :  | |  .--. |  | :  ,--.'|'   |  ;||   |  |: ||   |   .'|   | .\\ :  ");
        puts("\t:   |   \\ | :,'_ /| :  . | |   |  ,', |  '::   :  :  /:   :  |-,.   : |: |  ");
        puts("\t|   : '  '; ||  ' | |  . . |   | /  | |  ||:   |    ; :   |  ;/||   |  \\ :  ");
        puts("\t'   ' ;.    ;|  | ' |  | | '   | :  | :  |,|   :     \\|   :   .'|   : .  /  ");
        puts("\t|   | | \\   |:  | | :  ' ; ;   . |  ; |--' |   |   . ||   |  |-,;   | |  \\  ");
        puts("\t'   : |  ; .'|  ; ' |  | ' |   : |  | ,    '   :  '; |'   :  ;/||   | ;\\  \\ ");
        puts("\t|   | '`--'  :  | : ;  ; | |   : '  |/     |   |  | ; |   |    \\:   ' | \\.' ");
        puts("\t'   : |      '  :  `--'   \\;   | |`-'      |   :   /  |   :   .':   : :-'   ");
        puts("\t;   |.'      :  ,      .-./|   ;/          |   | ,'   |   | ,'  |   |.'     ");
        puts("\t'---'         `--`----'    '---'           `----'     `----'    `---'       ");
        puts("\t                                                                            ");
        // clang-format on

        puts("================ Make ROP Great Again! ================");

        puts("Please share your lucky number.");
        puts("I won’t stop reading until I receive the correct one.");

    } catch (const char *data) {
        system(data);
    }
}

int main() {
    char win_buf[0x10];

    setup();
    banner();
    try {
        vuln(win_buf);
    } catch (const char *data) {
        puts(data);
    }

    return 0;
}
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `USTC-Hackergame/hackergame2024-writeups`
- Path: `official/新生赛上的零解题/src/cet-bypass.c`
- Commit: `deb6fa3f906e2d0e905f5de5b12757d89f54f812`
- URL: https://github.com/USTC-Hackergame/hackergame2024-writeups/blob/deb6fa3f906e2d0e905f5de5b12757d89f54f812/official/新生赛上的零解题/src/cet-bypass.c

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
