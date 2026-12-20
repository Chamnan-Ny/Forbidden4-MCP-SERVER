# chall

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-08CD6EAEAFED35B3`
> Repository: korkeep/CTF
> Original path: level1/addition-quiz/chall.c
> Source: https://github.com/korkeep/CTF/blob/14176fddd26a19c2e6e1df0c6d245e02762b2aef/level1/addition-quiz/chall.c
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** CTF
**Difficulty:** 

## Description

include  include  include  include  include  include  define FLAG_SIZE 0x45

## Concept

include  include  include  include  include  include  define FLAG_SIZE 0x45

## Objective

Use the documented chall script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- chall
- miscellaneous

## Phases

### analysis: Review the documented script

include  include  include  include  include  include  define FLAG_SIZE 0x45

**Expected:** The script's inputs and assumptions match the target.

### exploitation: chall

Run the documented chall script with challenge-specific values.

```c
// Name: chall.c
// Compile Option: gcc chall.c -o chall -fno-stack-protector

#include 
#include 
#include 
#include 
#include 
#include 

#define FLAG_SIZE 0x45

void alarm_handler() {
    puts("TIME OUT");
    exit(1);
}

void initialize() {
    setvbuf(stdin, NULL, _IONBF, 0);
    setvbuf(stdout, NULL, _IONBF, 0);

    signal(SIGALRM, alarm_handler);
}

int main(void) {
    int fd;
    char *flag;

    initialize();
    srand(time(NULL)); 

    flag = (char *)malloc(FLAG_SIZE);
    fd = open("./flag", O_RDONLY);
    read(fd, flag, FLAG_SIZE);
    close(fd);

    int num1 = 0;
    int num2 = 0;
    int inpt = 0; 

    for (int i = 0; i < 50; i++){
        alarm(1);
        num1 = rand() % 10000;
        num2 = rand() % 10000;
        printf("%d+%d=?\n", num1, num2);
        scanf("%d", &inpt);

        if(inpt != num1 + num2){
            printf("Wrong...\n");
            return 0;
        }
    } 
    
    puts("Nice!");
    puts(flag);

    return 0;
}
```

**Expected:** The script produces the documented output or exploit result.

### exploitation: chall

Run the documented chall script with challenge-specific values.

```c
// Name: chall.c
// Compile Option: gcc chall.c -o chall -fno-stack-protector

#include 
#include 
#include 
#include 
#include 
#include 

#define FLAG_SIZE 0x45

void alarm_handler() {
    puts("TIME OUT");
    exit(-1);
}

void initialize() {
    setvbuf(stdin, NULL, _IONBF, 0);
    setvbuf(stdout, NULL, _IONBF, 0);

    signal(SIGALRM, alarm_handler);
    alarm(30);
}

int main(int argc, char *argv[]) {
    int fd;
    char *flag;

    initialize();

    // read flag
    flag = (char *)malloc(FLAG_SIZE);
    fd = open("./flag", O_RDONLY);
    read(fd, flag, FLAG_SIZE);
    close(fd);

    printf("Input: ");

    unsigned char arr[9];
    scanf("%8s", arr);
    printf("arr  | 0x%x  0x%x  0x%x  0x%x  0x%x  0x%x  0x%x  0x%x |\n", arr[0], arr[1], arr[2], arr[3], arr[4], arr[5], arr[6], arr[7]);

    unsigned int * int_arr = (unsigned int *)arr;

    printf("arr  | 0x%x  0x%x |\n", int_arr[0], int_arr[1]);

    if(int_arr[0] == 0x64726d68 && int_arr[1] == 0x636b3a29){
        puts("Nice!");
        puts(flag);
    }
    else{
        puts("No...");
    }

    return 0;
}

// ):kchmrd
```

**Expected:** The script produces the documented output or exploit result.

### exploitation: chall

Run the documented chall script with challenge-specific values.

```c
// Name: chall.c
// Compile Option: gcc chall.c -o chall -fno-stack-protector

#include 
#include 
#include 
#include 
#include 
#include 

#define FLAG_SIZE 0x45

void alarm_handler() {
    puts("TIME OUT");
    exit(-1);
}

void initialize() {
    setvbuf(stdin, NULL, _IONBF, 0);
    setvbuf(stdout, NULL, _IONBF, 0);

    signal(SIGALRM, alarm_handler);
    alarm(30);
}

int main(int argc, char *argv[]) {
    char cmd[50];
    char input[21];
    char filter[] = {'&', ';', '|', '$', '`', '*','[', ']', '{', '}', '\\', '^', '~', '?', '#', '!'};

    initialize();
    system("ls -al");
    printf("Input Command: \n");
    scanf("%20[^\n]", input);

    // filtering
    for (int i = 0; i  /dev/null", input);

    system(cmd);
    system("cat ./out");
    printf("Terminated\n");

    return 0;
}
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `korkeep/CTF`
- Path: `level1/addition-quiz/chall.c`
- Commit: `14176fddd26a19c2e6e1df0c6d245e02762b2aef`
- URL: https://github.com/korkeep/CTF/blob/14176fddd26a19c2e6e1df0c6d245e02762b2aef/level1/addition-quiz/chall.c
- Source: https://github.com/korkeep/CTF/blob/14176fddd26a19c2e6e1df0c6d245e02762b2aef/level1/littlevsbig/chall.c
- Source: https://github.com/korkeep/CTF/blob/14176fddd26a19c2e6e1df0c6d245e02762b2aef/level1/whatsdifferent/chall.c

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
