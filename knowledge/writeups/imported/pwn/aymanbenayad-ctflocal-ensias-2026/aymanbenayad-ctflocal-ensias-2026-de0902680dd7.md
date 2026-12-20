# auth

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-2CC9F0FC810C9BE7`
> Repository: aymanbenayad/CTFLocal-ENSIAS-2026
> Original path: pwn/auth/auth.c
> Source: https://github.com/aymanbenayad/CTFLocal-ENSIAS-2026/blob/6ae0d27a4648397d2b4784a3ac4eb8da999f9e35/pwn/auth/auth.c
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `mitigations`
**Platform:** CTFLocal ENSIAS 2026
**Difficulty:** 

## Description

gcc -fno-stack-protector -no-pie -o auth auth.c

## Concept

gcc -fno-stack-protector -no-pie -o auth auth.c

## Objective

Use the documented auth script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- auth
- binary_exploitation

## Tools

file

## Phases

### analysis: Review the documented script

gcc -fno-stack-protector -no-pie -o auth auth.c

**Expected:** The script's inputs and assumptions match the target.

### exploitation: auth

Run the documented auth script with challenge-specific values.

```c
/*
 gcc -fno-stack-protector -no-pie -o auth auth.c
*/

#include 
#include 
#include 

int admin(){
    FILE *fptr = fopen("flag.txt", "r");
    if (fptr == NULL){
        printf("flag.txt not found\n");
        return 1;
    }
    
    char flag[64];
    while (fgets(flag, sizeof(flag), fptr) != NULL){
        printf("Welcome admin! Here's your flag: %s", flag);
    }
    fclose(fptr);
    return 0;
}

int user(char *username){
    printf("Hello %s! The password authenfication will soon be added don't worry!\n", username);
        return 0;
}

int main(){
    setbuf(stdout, NULL);
    char admin_pass[] = "ꓷꓤOMSSⱯꓒ";
    char password[64];
    char username[64];
    printf("Username: ");
    fgets(username, 0x64 , stdin);
    username[strcspn(username,"\n")] = 0;
    if(strcmp(username, "admin")==0 && strcmp(password, admin_pass)==0){
        admin();
        return 0;
    }
    user(username);

    return 0;
}
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `aymanbenayad/CTFLocal-ENSIAS-2026`
- Path: `pwn/auth/auth.c`
- Commit: `6ae0d27a4648397d2b4784a3ac4eb8da999f9e35`
- URL: https://github.com/aymanbenayad/CTFLocal-ENSIAS-2026/blob/6ae0d27a4648397d2b4784a3ac4eb8da999f9e35/pwn/auth/auth.c

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
