# src

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-601E7AE12F9A8E4E`
> Repository: WuerthPhoenix/wpctf2025
> Original path: challenges/pwn/medium/pwnlemetry/src/main.c
> Source: https://github.com/WuerthPhoenix/wpctf2025/blob/8dfbc16c6dcc43976fcd225208d5e466def5781a/challenges/pwn/medium/pwnlemetry/src/main.c
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `general`
**Platform:** Wpctf 2025
**Difficulty:** 

## Description

include "client.h" include "server.h" include  include  include

## Concept

include "client.h" include "server.h" include  include  include

## Objective

Use the documented src script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- src
- binary_exploitation

## Phases

### analysis: Review the documented script

include "client.h" include "server.h" include  include  include

**Expected:** The script's inputs and assumptions match the target.

### exploitation: src

Run the documented src script with challenge-specific values.

```c
#include "client.h"
#include "server.h"
#include 
#include 
#include 

int main(int argc, char **argv) {
  bool run_server = false;
  const char *mon_data = "monitors.dat";
  uint16_t port = DEFAULT_PORT;

  for (int i = 1; i < argc; ++i) {
    if (strcmp(argv[i], "--server") == 0)
      run_server = true;
    else if (strncmp(argv[i], "--monitors=", 11) == 0)
      mon_data = argv[i] + 11;
    else if (strcmp(argv[i], "--port") == 0 && i + 1 < argc) {
      port = (uint16_t)atoi(argv[++i]);
    } else {
      fprintf(stderr, "Unknown arg: %s\n", argv[i]);
    }
  }

  srand(time(NULL));

  if (run_server) {
    start_server(mon_data, port);
    return 0;
  }

  // default: client mode (interactive REPL) unless --no-client
  start_client(port);
  return 0;
}
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `WuerthPhoenix/wpctf2025`
- Path: `challenges/pwn/medium/pwnlemetry/src/main.c`
- Commit: `8dfbc16c6dcc43976fcd225208d5e466def5781a`
- URL: https://github.com/WuerthPhoenix/wpctf2025/blob/8dfbc16c6dcc43976fcd225208d5e466def5781a/challenges/pwn/medium/pwnlemetry/src/main.c

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
