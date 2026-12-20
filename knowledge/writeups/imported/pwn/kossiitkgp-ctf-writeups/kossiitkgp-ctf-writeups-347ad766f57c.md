# Sqlate

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-363AE98453FE443B`
> Repository: kossiitkgp/ctf-writeups
> Original path: irisctf/pwn/sqlate/README.md
> Source: https://github.com/kossiitkgp/ctf-writeups/blob/6bf2baabd59a04a140692ba724ae05ba08198d00/irisctf/pwn/sqlate/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `buffer_overflow`
**Platform:** Irisctf
**Difficulty:** 

## Description

What the program is doing is creating something similar to Pastebin. It creates a user they have. There are 7 operations the user can perform And a secret 7th operation What action_sys() does is print the flag from the server, so our goal is to execute operation 7. However this is where the issue arises since we, the default user, does not have the root permission flag. So our goal is to get root perms, and execute operation 7.

## Concept

The 2nd menu option, "update a paste", lets you convert the contents of a paste to hex. Now this is the smart part. Converting a string to its hex representation would double the length, since one byte in hex is represented by two characters. And the contents of a paste have a max size of 256 characters Which means the input we pass to the hex function should not be greater than 128 characters. However the protection against this is not properly implemented as we can see the program is allowing us to input 192 characters, which means we can overflow (192 - 128) * 2 bytes. Now using this what would we try to modify? We want root perms, so we would try to change the value of our user's flags.

## Objective

Reproduce the documented solution for Sqlate and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Understanding the program
- Understanding the program (command 2)
- Understanding the program (command 3)
- The vulnerability

## Tools

netcat, gdb, file

## Phases

### analysis: Understanding the program

What the program is doing is creating something similar to Pastebin. It creates a user they have. There are 7 operations the user can perform And a secret 7th operation What action_sys() does is print the flag from the server, so our goal is to execute operation 7. However this is where the issue arises since we, the default user, does not have the root permission flag. So our goal is to get root perms, and execute operation 7.

```c
struct user {
    int userId;
    uint64_t flags;
    char username[256];
    char password[256];
};
```

### analysis: Understanding the program (command 2)

What the program is doing is creating something similar to Pastebin. It creates a user they have. There are 7 operations the user can perform And a secret 7th operation What action_sys() does is print the flag from the server, so our goal is to execute operation 7. However this is where the issue arises since we, the default user, does not have the root permission flag. So our goal is to get root perms, and execute operation 7.

```c
printf(
    "\n===== SQLate =====\n"
    "1) Create new Paste\n"
    "2) Update a Paste\n"
    "3) Show a Paste\n"
    "4) List all Pastes\n"
    "5) Login / Register\n"
    "6) Exit\n"
    "\n"
    "> "
);
```

### analysis: Understanding the program (command 3)

What the program is doing is creating something similar to Pastebin. It creates a user they have. There are 7 operations the user can perform And a secret 7th operation What action_sys() does is print the flag from the server, so our goal is to execute operation 7. However this is where the issue arises since we, the default user, does not have the root permission flag. So our goal is to get root perms, and execute operation 7.

```c
case '7': {
    if (!check_permissions(permission_root)) continue;

    action_sys();
    continue;
}
```

### analysis: The vulnerability

The 2nd menu option, "update a paste", lets you convert the contents of a paste to hex. Now this is the smart part. Converting a string to its hex representation would double the length, since one byte in hex is represented by two characters. And the contents of a paste have a max size of 256 characters Which means the input we pass to the hex function should not be greater than 128 characters. However the protection against this is not properly implemented as we can see the program is allowing

```c
struct paste {
    int rowId;
    char title[256];
    char language[256];
    char content[256];
};
```

### analysis: The vulnerability (command 2)

The 2nd menu option, "update a paste", lets you convert the contents of a paste to hex. Now this is the smart part. Converting a string to its hex representation would double the length, since one byte in hex is represented by two characters. And the contents of a paste have a max size of 256 characters Which means the input we pass to the hex function should not be greater than 128 characters. However the protection against this is not properly implemented as we can see the program is allowing

```c
} else if (c == '2') {
    if (strlen(line_buffer) > 192) err(EXIT_FAILURE, "Attempted to overflow!");
}
```

### exploitation: Exploiting the Binary

Thankfully the binary is not stripped and we are given the symbols table. Opening up the binary in gdb we can see the addresses of paste and current_user. (I first ran the binary and set a breakpoint at action_update()) We can see they are 0x320 bytes appart. Now the writeup mentioned something interesting and said that they were both in the .bss section of the binary. Straight from Wikipedia: In computer programming, the block starting symbol is the portion of an object file, executable, or ass

```bash
gef➤  print &paste
$1 = (struct paste *) 0x55555567cb00 
gef➤  print &current_user
$2 = (struct user *) 0x55555567ce20
```

### exploitation: Exploiting the Binary (command 2)

Thankfully the binary is not stripped and we are given the symbols table. Opening up the binary in gdb we can see the addresses of paste and current_user. (I first ran the binary and set a breakpoint at action_update()) We can see they are 0x320 bytes appart. Now the writeup mentioned something interesting and said that they were both in the .bss section of the binary. Straight from Wikipedia: In computer programming, the block starting symbol is the portion of an object file, executable, or ass

```c
struct paste paste;
struct user current_user;
```

### exploitation: Exploiting the Binary (command 3)

Thankfully the binary is not stripped and we are given the symbols table. Opening up the binary in gdb we can see the addresses of paste and current_user. (I first ran the binary and set a breakpoint at action_update()) We can see they are 0x320 bytes appart. Now the writeup mentioned something interesting and said that they were both in the .bss section of the binary. Straight from Wikipedia: In computer programming, the block starting symbol is the portion of an object file, executable, or ass

```c
void login_anonymous() {
  current_user.userId = -1;
  current_user.flags =
      permission_create | permission_update | permission_view | permission_list;
  strcpy(current_user.username, "anonymous");
}
```

## Source

- Repository: `kossiitkgp/ctf-writeups`
- Path: `irisctf/pwn/sqlate/README.md`
- Commit: `6bf2baabd59a04a140692ba724ae05ba08198d00`
- URL: https://github.com/kossiitkgp/ctf-writeups/blob/6bf2baabd59a04a140692ba724ae05ba08198d00/irisctf/pwn/sqlate/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
