# Fridge TODO List

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-4E379FB534534CF9`
> Repository: Dvd848/CTFs
> Original path: 2018_GoogleCTF_BQ/Fridge_TODO_List.md
> Source: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2018_GoogleCTF_BQ/Fridge_TODO_List.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `mitigations`
**Platform:** 2018 GoogleCTF BQ
**Difficulty:** 

## Description

One of the main selling points of smart fridge 2000 over the smart fridge 1999 is that it comes with a TODO list network service. We heard that Wintermuted uses this list as a password storage, maybe you can find a bug to leak their notes? Luckily we found the source code of the TODO list on the vendor's website. A binary file was attached.

## Concept

One of the main selling points of smart fridge 2000 over the smart fridge 1999 is that it comes with a TODO list network service. We heard that Wintermuted uses this list as a password storage, maybe you can find a bug to leak their notes? Luckily we found the source code of the TODO list on the vendor's website. A binary file was attached.

## Objective

Reproduce the documented solution for Fridge TODO List and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Description:
- Solution:
- Solution: (command 2)
- Solution: (command 3)

## Tools

python, pwntools, gdb, file, radare2

## Phases

### analysis: Description:

One of the main selling points of smart fridge 2000 over the smart fridge 1999 is that it comes with a TODO list network service. We heard that Wintermuted uses this list as a password storage, maybe you can find a bug to leak their notes? Luckily we found the source code of the TODO list on the vendor's website. A binary file was attached.

```c
#define _GNU_SOURCE
#include 
#include 
#include 
#include 
#include 
#include 
#include 
#include 
#include 
#include 
#include 
#include 

const char BANNER[] = "\
███████╗███╗   ███╗ █████╗ ██████╗ ████████╗    ███████╗██████╗ ██╗██████╗  ██████╗ ███████╗    ██████╗  ██████╗  ██████╗  ██████╗        \n\
██╔════╝████╗ ████║██╔══██╗██╔══██╗╚══██╔══╝    ██╔════╝██╔══██╗██║██╔══██╗██╔════╝ ██╔════╝    ╚════██╗██╔═████╗██╔═████╗██╔═████╗       \n\
███████╗██╔████╔██║███████║██████╔╝   ██║       █████╗  ██████╔╝██║██║  ██║██║  ███╗█████╗       █████╔╝██║██╔██║██║██╔██║██║██╔██║       \n\
╚════██║██║╚██╔╝██║██╔══██║██╔══██╗   ██║       ██╔══╝  ██╔══██╗██║██║  ██║██║   ██║██╔══╝      ██╔═══╝ ████╔╝██║████╔╝██║████╔╝██║       \n\
███████║██║ ╚═╝ ██║██║  ██║██║  ██║   ██║       ██║     ██║  ██║██║██████╔╝╚██████╔╝███████╗    ███████╗╚██████╔╝╚██████╔╝╚██████╔╝       \n\
╚══════╝╚═╝     ╚═╝╚═╝  ╚═╝╚═╝  ╚═╝   ╚═╝       ╚═╝     ╚═╝  ╚═╝╚═╝╚═════╝  ╚═════╝ ╚══════╝    ╚══════╝ ╚═════╝  ╚═════╝  ╚═════╝        \n\
                                                                                                                                          \n\
 █████╗ ██████╗ ██╗   ██╗ █████╗ ███╗   ██╗ ██████╗███████╗██████╗     ████████╗ ██████╗ ██████╗  ██████╗     ██╗     ██╗███████╗████████╗\n\
██╔══██╗██╔══██╗██║   ██║██╔══██╗████╗  ██║██╔════╝██╔════╝██╔══██╗    ╚══██╔══╝██╔═══██╗██╔══██╗██╔═══██╗    ██║     ██║██╔════╝╚══██╔══╝\n\
███████║██║  ██║██║   ██║███████║██╔██╗ ██║██║     █████╗  ██║  ██║       ██║   ██║   ██║██║  ██║██║   ██║    ██║     ██║███████╗   ██║   \n\
██╔══██║██║  ██║╚██╗ ██╔╝██╔══██║██║╚██╗██║██║     ██╔══╝  ██║  ██║       ██║   ██║   ██║██║  ██║██║   ██║    ██║     ██║╚════██║   ██║   \n\
██║  ██║██████╔╝ ╚████╔╝ ██║  ██║██║ ╚████║╚██████╗███████╗██████╔╝       ██║   ╚██████╔╝██████╔╝╚██████╔╝    ███████╗██║███████║   ██║   \n\
╚═╝  ╚═╝╚═════╝   ╚═══╝  ╚═╝  ╚═╝╚═╝  ╚═══╝ ╚═════╝╚══════╝╚═════╝        ╚═╝    ╚═════╝ ╚═════╝  ╚═════╝     ╚══════╝╚═╝╚══════╝   ╚═╝   ";

const char MENU[] = "\n\
Hi %s, what would you like to do?\n\
1) Print TODO list\n\
2) Print TODO entry\n\
3) Store TODO entry\n\
4) Delete TODO entry\n\
5) Remote administration\n\
6) Exit\n\
> ";
const char OUT_OF_BOUNDS_MESSAGE[] = "Sorry but this model only supports 128 TODO list entries.\nPlease upgrade to the Smart Fridge 3001 for increased capacity.";

#define TODO_COUNT 128
#define TODO_LENGTH 48

int todo_fd;
char username[64];
char todos[TODO_COUNT*TODO_LENGTH];

void init() {
  system("mkdir todos 2>/dev/null");
  setlinebuf(stdout);
}

void read_line(char *buf, size_t buf_sz) {
  if (!fgets(buf, buf_sz, stdin)) {
    err(1, "fgets()");
  }
  size_t read_cnt = strlen(buf);
  if (read_cnt && buf[read_cnt-1] == '\n') {
    buf[read_cnt-1] = 0;
  }
}

bool read_all(int fd, char *buf, size_t read_sz) {
  while (read_sz) {
    ssize_t num_read = read(fd, buf, read_sz);
    if (num_read <= 0) {
      return false;
    }
    read_sz -= num_read;
    buf += num_read;
  }
  return true;
}

void write_all(int fd, char *buf, size_t write_sz) {
  while (write_sz) {
    ssize_t num_written = write(fd, buf, write_sz);
    if (num_written <= 0) {
      err(1, "write");
    }
    write_sz -= num_written;
    buf += num_written;
  }
}

bool string_is_alpha(const char *s) {
  for (; *s; s++) {
    if (!isalpha(*s)) {
      return false;
    }
  }
  return true;
}

bool list_is_empty() {
  for (int i = 0; i < TODO_COUNT; i++) {
    if(todos[i*TODO_LENGTH]) {
      return false;
    }
  }
  return true;
}

void print_list() {
  if (list_is_empty()) {
    puts("Your TODO list is empty. Enjoy your free time!");
    return;
  }
  puts("+=====+=================================================================+");
  for (int i = 0; i < TODO_COUNT; i++) {
    if(todos[i*TODO_LENGTH]) {
      printf("| %3d | %-63s |\n", i, &todos[i*TODO_LENGTH]);
    }
  }
  puts("+=====+=================================================================+");
}

void open_todos() {
  char todos_filename[PATH_MAX] = "todos/";
  strncat(todos_filename, username, sizeof(todos_filename)-strlen(todos_filename) - 1);

  todo_fd = open(todos_filename, O_RDWR);
  if (todo_fd != -1 && read_all(todo_fd, todos, sizeof(todos))) {
    if (!list_is_empty()) {
      print_list();
    }
  } else {
    todo_fd = open(todos_filename, O_RDWR | O_CREAT | O_TRUNC, 0600);
    if (todo_fd == -1) {
      err(1, "Could not create TODO storage file");
    }
  }
}

void authenticate() {
  printf("user: ");
  fflush(stdout);
  read_line(username, sizeof(username));

  if (!string_is_alpha(username)) {
    errx(1, "username can only consist of [a-zA-Z]");
  }
}

int read_int() {
  char buf[128];
  read_line(buf, sizeof(buf));
  return atoi(buf);
}

void store_todos() {
  write_all(todo_fd, todos, sizeof(todos));
  close(todo_fd);
}

void store_todo() {
  printf("In which slot
```

### exploitation: Solution:

The program offers a TODO-list management interface. It allows to read, store and delete TODO entries from the list, where each TODO entry is essentially a chunk of length TODO_LENGTH reserved in the todo global (todos[TODO_COUNT*TODO_LENGTH]). Accessing entry idx is done by referencing todos[idx*TODO_LENGTH]. Now, int idx is usually controlled by the user, but is checked against the upper bound of TODO_COUNT. One obvious bug, is that since idx should be limited to the maximum value of TODO_COUN

```c
int read_int() {
  char buf[128];
  read_line(buf, sizeof(buf));
  return atoi(buf);
}
```

**Expected:** root@kali:/media/sf_CTFs/google/todo# r2 todo
 -- Thank you for using radare2. Have a nice night!
[0x00000a10]> aaaa
[x] Analyze all flags starting with sym. and entry0 (aa)
[x] Analyze function calls (aac)
[x] Analyze len bytes of instructions for references (aar)
[x] Constructing a function name for fcn.* and sym.func.* functions (aan)
[x] Enable constraint types analysis for variables
[0x00000a10]> f~todos
0x0000251a 24 str.mkdir_todos_2__dev_null
0x00000f58 45 sym.store_todos
0x00203140 6144 obj.todos
0x00000db8 280 sym.open_todos
[0x00000a10]> s obj.todos
[0x00203140]> pd 2
            ;-- todos:
            ; XREFS: DATA 0x00000cf3  DATA 0x00000d62  DATA 0x00000d80  DATA 0x00000e59  DATA 0x00000f67  DATA 0x00001000
            ; XREFS: DATA 0x00001074  DATA 0x000010ef
            0x00203140      0000           add byte [rax], al
            0x00203142      0000           add byte [rax], al

[0x00203140]> s obj.todos - (1*48)
[0x00203110]> pd 2
            0x00203110      0000    
...
>>> from pwn import *
>>> e = ELF("todo")
[*] '/media/sf_CTFs/google/todo/todo'
    Arch:     amd64-64-little
    RELRO:    Partial RELRO
    Stack:    No canary found
    NX:       NX enabled

### exploitation: Solution: (command 2)

The program offers a TODO-list management interface. It allows to read, store and delete TODO entries from the list, where each TODO entry is essentially a chunk of length TODO_LENGTH reserved in the todo global (todos[TODO_COUNT*TODO_LENGTH]). Accessing entry idx is done by referencing todos[idx*TODO_LENGTH]. Now, int idx is usually controlled by the user, but is checked against the upper bound of TODO_COUNT. One obvious bug, is that since idx should be limited to the maximum value of TODO_COUN

```c
if (!fgets(buf, buf_sz, stdin)) { // ") and get a shell
  if (read_cnt && buf[read_cnt-1] == '\n') {
    buf[read_cnt-1] = 0;
  }
```

**Expected:** root@kali:/media/sf_CTFs/google/todo# r2 todo
 -- Thank you for using radare2. Have a nice night!
[0x00000a10]> aaaa
[x] Analyze all flags starting with sym. and entry0 (aa)
[x] Analyze function calls (aac)
[x] Analyze len bytes of instructions for references (aar)
[x] Constructing a function name for fcn.* and sym.func.* functions (aan)
[x] Enable constraint types analysis for variables
[0x00000a10]> f~todos
0x0000251a 24 str.mkdir_todos_2__dev_null
0x00000f58 45 sym.store_todos
0x00203140 6144 obj.todos
0x00000db8 280 sym.open_todos
[0x00000a10]> s obj.todos
[0x00203140]> pd 2
            ;-- todos:
            ; XREFS: DATA 0x00000cf3  DATA 0x00000d62  DATA 0x00000d80  DATA 0x00000e59  DATA 0x00000f67  DATA 0x00001000
            ; XREFS: DATA 0x00001074  DATA 0x000010ef
            0x00203140      0000           add byte [rax], al
            0x00203142      0000           add byte [rax], al

[0x00203140]> s obj.todos - (1*48)
[0x00203110]> pd 2
            0x00203110      0000    
...
>>> from pwn import *
>>> e = ELF("todo")
[*] '/media/sf_CTFs/google/todo/todo'
    Arch:     amd64-64-little
    RELRO:    Partial RELRO
    Stack:    No canary found
    NX:       NX enabled

### exploitation: Solution: (command 3)

The program offers a TODO-list management interface. It allows to read, store and delete TODO entries from the list, where each TODO entry is essentially a chunk of length TODO_LENGTH reserved in the todo global (todos[TODO_COUNT*TODO_LENGTH]). Accessing entry idx is done by referencing todos[idx*TODO_LENGTH]. Now, int idx is usually controlled by the user, but is checked against the upper bound of TODO_COUNT. One obvious bug, is that since idx should be limited to the maximum value of TODO_COUN

```bash
gdb-peda$ disas write_all
Dump of assembler code for function write_all:
...
   0x0000555555554c43 :    call   0x555555554910 
...
```

**Expected:** root@kali:/media/sf_CTFs/google/todo# r2 todo
 -- Thank you for using radare2. Have a nice night!
[0x00000a10]> aaaa
[x] Analyze all flags starting with sym. and entry0 (aa)
[x] Analyze function calls (aac)
[x] Analyze len bytes of instructions for references (aar)
[x] Constructing a function name for fcn.* and sym.func.* functions (aan)
[x] Enable constraint types analysis for variables
[0x00000a10]> f~todos
0x0000251a 24 str.mkdir_todos_2__dev_null
0x00000f58 45 sym.store_todos
0x00203140 6144 obj.todos
0x00000db8 280 sym.open_todos
[0x00000a10]> s obj.todos
[0x00203140]> pd 2
            ;-- todos:
            ; XREFS: DATA 0x00000cf3  DATA 0x00000d62  DATA 0x00000d80  DATA 0x00000e59  DATA 0x00000f67  DATA 0x00001000
            ; XREFS: DATA 0x00001074  DATA 0x000010ef
            0x00203140      0000           add byte [rax], al
            0x00203142      0000           add byte [rax], al

[0x00203140]> s obj.todos - (1*48)
[0x00203110]> pd 2
            0x00203110      0000    
...
>>> from pwn import *
>>> e = ELF("todo")
[*] '/media/sf_CTFs/google/todo/todo'
    Arch:     amd64-64-little
    RELRO:    Partial RELRO
    Stack:    No canary found
    NX:       NX enabled

## Source

- Repository: `Dvd848/CTFs`
- Path: `2018_GoogleCTF_BQ/Fridge_TODO_List.md`
- Commit: `eaad41f2cb9679fd9be8ce6ab36018ec48008228`
- URL: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2018_GoogleCTF_BQ/Fridge_TODO_List.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
