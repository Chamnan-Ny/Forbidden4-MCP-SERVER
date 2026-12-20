# target

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-8D4A7C375780B1BE`
> Repository: BSidesSF/ctf-2023-release
> Original path: rop-petting-zoo-1/challenge/target/target.c
> Source: https://github.com/BSidesSF/ctf-2023-release/blob/d70810417443c014be4496ece97787db2d75e7ee/rop-petting-zoo-1/challenge/target/target.c
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** CTF 2023 Release
**Difficulty:** 

## Description

We always have to build the gadgets array

## Concept

We always have to build the gadgets array

## Objective

Use the documented target script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- target
- miscellaneous

## Tools

file

## Phases

### analysis: Review the documented script

We always have to build the gadgets array

**Expected:** The script's inputs and assumptions match the target.

### exploitation: target

Run the documented target script with challenge-specific values.

```c
#include 
#include 
#include 
#include 
#include 
#include 
#include 
#include 

#define ALLOC_AMOUNT 2048
#define BASE ((void*)0x13370000)

#define FLAG1 "<REDACTED_FLAG>"
#define FLAG2 "<REDACTED_FLAG>"
#define FLAG3 "<REDACTED_FLAG>"

char *flag_filename = NULL;
void *writable_memory;

void exitfunc() {
  if(flag_filename) {
    unlink(flag_filename);
    munmap(flag_filename, L_tmpnam + 1);
    flag_filename = NULL;
  }
}

void sighandler(int no) {
  exit(no);
}

typedef struct {
  char *code;
  uint8_t length;
  char *instruction;
  char *description;
  uint8_t prompt_for_integer;
} entry_t;

typedef struct {
  void *function;
  char *name;
  char *description;
  uint32_t argcount;
} function_entry_t;

void usage(char *name) {
  fprintf(stderr, "Usage: %s  [code]\n", name);
  exit(0);
}

typedef enum {
  CHECK,
  RUN,
} run_mode_t;

void *get_writable_memory() {
  return writable_memory;
}

char *get_etc_passwd() {
  return "/etc/passwd";
}

char *get_hello_world() {
  return "Hello world!";
}

char *get_letter_r() {
  return "r";
}

void print_flag() {
  printf("%s\n", FLAG1);
}

char *return_flag() {
  return FLAG2;
}

char *write_flag_to_file() {
  if(flag_filename) {
    unlink(flag_filename);
    munmap(flag_filename, L_tmpnam + 1);
    flag_filename = NULL;
  }

  flag_filename = mmap((void*)(uint64_t)(rand() & 0xFFFFFF00), L_tmpnam + 1, PROT_READ | PROT_WRITE, MAP_ANONYMOUS | MAP_PRIVATE, 0, 0);
  tmpnam(flag_filename);

  FILE *f = fopen(flag_filename, "w");
  fputs(FLAG3, f);
  fclose(f);

  return flag_filename;
}

void main(int argc, char *argv[]) {
  alarm(30);
  srand(time(NULL));

  if(argc  seconds",
      1
    },
    {
      fopen,
      "fopen(path, mode)",
      "Open  with the mode ",
      2
    },
    {
      fgets,
      "fgets(buf, size, stream)",
      "Read  bytes from the open file  into the buffer ",
      3
    },
    {
      puts,
      "puts(s)",
      "Print the string ",
      1
    },
    {
      exit,
      "exit(code)",
      "Exit with the code ",
      1
    },
    {
      get_writable_memory,
      "get_writable_memory()",
      "Return a pointer to a 1024-byte buffer (will always return the same buffer)",
      0
    },
    {
      get_hello_world,
      "get_hello_world()",
      "Return a pointer to the string \\\"Hello world!\\\"",
      0
    },
    {
      get_etc_passwd,
      "get_etc_passwd()",
      "Return a pointer to the string \\\"/etc/passwd\\\"",
      0
    },
    {
      get_letter_r,
      "get_letter_r()",
      "Returns a pointer to the string \\\"r\\\"",
      0
    },
    { 0, 0, 0 }
  };

  function_entry_t targets[] = {
    {
      print_flag,
      "print_flag()",
      "Prints the level 1 flag to stdout (which you can see)",
      0
    },
    {
      return_flag,
      "return_flag()",
      "Returns a pointer to the level 2 flag, which can be printed by a function such as puts()",
      0
    },
    {
      write_flag_to_file,
      "write_flag_to_file()",
      "Writes the level 3 flag to a random file, which can be accessed with functions such as fopen() / fgets() / puts()",
      0
    },

    { 0, 0, 0 }
  };

  uint8_t *code_buffer = mmap(BASE, ALLOC_AMOUNT, PROT_READ | PROT_WRITE | PROT_EXEC, MAP_ANONYMOUS | MAP_PRIVATE, 0, 0);
  uint8_t *ptr_code_buff = code_buffer;

  if(mode == CHECK) {
    printf("[\n");
  }

  /* We always have to build the gadgets array */
  int i;
  for(i = 0; entries[i].code; i++) {
    memcpy(ptr_code_buff, entries[i].code, entries[i].length);
    if(mode == CHECK) {
      printf("  {\n");
      printf("    \"name\": \"%s\",\n", entries[i].instruction);
      printf("    \"address\": %lu,\n", (uint64_t)ptr_code_buff);
      printf("    \"description\": \"%s\",\n", entries[i].description);
      printf("    \"type\": \"gadgets\",\n");
      printf("    \"prompt_for_integer\": %d\n", entries[i].prompt_for_integer);
      printf("  },\n");
    }
    ptr_code_buff += entries[i].length;
  }

  /* We only need to print the functions in CHECK mode */
  if(mode == CHECK) {
    for(i = 0; functions[i].function; i++) {
      printf("  {\n");
      printf("    \"name\": \"%s\",\n", functions[i].name);
      printf("    \"address\": %lu,\n", (uint64_t) functions[i].function);
      printf("    \"description\": \"%s\",\n", functions[i].description);
      printf("    \"type\": \"functions\",\n");
      printf("    \"argcount\": %d,\n", functions[i].argcount);
      printf("    \"prompt_for_integer\": 0\n");
      printf("  },\n");
    }

    for(i = 0; targets[i].function; i++) {
      printf("  {\n");
      printf("    \"name\": \"%s\",\n", targets[i].name);
      printf("    \"address\": %lu,\n", (uint64_t) targets[i].function);
      printf("    \"description\": \"%s\",\n", targets[i].description);
      printf("    \"type\": \"target-function\",\n");
      printf("    \"argcount\": %d,\n", targets[i].argcount);
      printf("    \"prompt_for_integer\": 0\n");
      printf("  }\n");

      /* Don't print a comma on the last one (JSON!!) */
      if(targets[i + 1].function) {
        printf(",\n");
      }
    }

    /* Terminate */
    printf("\n]\n");
    exit(0);
  }

  // Set up the writable memory
  writable_memory = malloc(1024);
  bzero(writable_memory, 1024);

  uint8_t *return_address = ((uint8_t*)__builtin_frame_address(0)) + 8;
  for(i = 0; i < strlen(argv[2]); i += 2) {
    sscanf(argv[2] + i, "%2hhx", return_address);
    return_address++;
  }

  // Make sure the next thing is nothing
  bzero(return_address, 16);

  // This will delete temp files
  atexit(exitfunc);
  signal(SIGSEGV, sighandler);
  signal(SIGILL, sighandler);
  signal(SIGTERM, sighandler);
  signal(SIGALRM, sighandler);

  __asm__("int $3");
}
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `BSidesSF/ctf-2023-release`
- Path: `rop-petting-zoo-1/challenge/target/target.c`
- Commit: `d70810417443c014be4496ece97787db2d75e7ee`
- URL: https://github.com/BSidesSF/ctf-2023-release/blob/d70810417443c014be4496ece97787db2d75e7ee/rop-petting-zoo-1/challenge/target/target.c

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
