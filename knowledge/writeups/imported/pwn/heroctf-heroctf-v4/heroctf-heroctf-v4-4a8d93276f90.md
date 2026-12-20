# Login

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-8D10A46F67FCBD9D`
> Repository: HeroCTF/HeroCTF_v4
> Original path: Pwn/Login/README.md
> Source: https://github.com/HeroCTF/HeroCTF_v4/blob/33057ed37e9c119c4ac9f949c9c14c451e46af4c/Pwn/Login/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `heap_exploitation`
**Platform:** HeroCTF V 4
**Difficulty:** 

## Description

Login and get the flag! Host : pwn.heroctf.fr Port : 8002 Format : <REDACTED_FLAG> Author : SoEasY

## Concept

Login and get the flag! Host : pwn.heroctf.fr Port : 8002 Format : <REDACTED_FLAG> Author : SoEasY

## Objective

Reproduce the documented solution for Login and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write up
- Write up (command 2)
- Write up (command 3)

## Tools

python, pwntools, file

## Phases

### analysis: Write up

Launching the challenge, we can see a menu with different choices: After some reversing we cann see that the challenge is manipulating some user structure that we can recreate in IDA: Let's take a look at the create_user() function (to simplify the code I've set the good variable types with our freshly created structure): There are differents steps in a user creation: the user's name is set in a buffer allocated with a malloc(0x32), asked to the user the user's tpe is set in a buffer allocated w

```bash
./Login
################
#     Menu     #
################

1) Create user
2) Delete user
3) Admin login
4) EXIT

--> Your choice:
```

### analysis: Write up (command 2)

Launching the challenge, we can see a menu with different choices: After some reversing we cann see that the challenge is manipulating some user structure that we can recreate in IDA: Let's take a look at the create_user() function (to simplify the code I've set the good variable types with our freshly created structure): There are differents steps in a user creation: the user's name is set in a buffer allocated with a malloc(0x32), asked to the user the user's tpe is set in a buffer allocated w

```c
typedef struct {
	char* name;
	char* type;
} user_t;
```

### analysis: Write up (command 3)

Launching the challenge, we can see a menu with different choices: After some reversing we cann see that the challenge is manipulating some user structure that we can recreate in IDA: Let's take a look at the create_user() function (to simplify the code I've set the good variable types with our freshly created structure): There are differents steps in a user creation: the user's name is set in a buffer allocated with a malloc(0x32), asked to the user the user's tpe is set in a buffer allocated w

```c
void __fastcall add_user()
{
  char *user_name; // [rsp+8h] [rbp-18h]
  char *user_type; // [rsp+10h] [rbp-10h]
  user_t *user; // [rsp+18h] [rbp-8h]

  if ( nb_users == 8 ){
    puts("[-] Maximum users number reached!");
  
  }else{
    user_name = (char *)malloc(0x32uLL);
    user_type = (char *)malloc(0x32uLL);

    printf("\n[+] Username: ");
    fflush(stdout);
    fgets(user_name, 45, stdin);
    user_name[strcspn(user_name, "\n")] = 0;

    strcpy(user_type, "user");
    user = &users[nb_users];
    user->user_name = user_name;
    user->user_type = user_type;

    printf("[+] Created with user ID n°%d\n", (unsigned int)nb_users);
    ++nb_users;
  }
}
```

## Source

- Repository: `HeroCTF/HeroCTF_v4`
- Path: `Pwn/Login/README.md`
- Commit: `33057ed37e9c119c4ac9f949c9c14c451e46af4c`
- URL: https://github.com/HeroCTF/HeroCTF_v4/blob/33057ed37e9c119c4ac9f949c9c14c451e46af4c/Pwn/Login/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
