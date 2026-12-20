# src

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-2B056E4FFFF0CE6F`
> Repository: DiceGang/dicectf-2023-challenges
> Original path: pwn/dicer-visor/src/src/main.c
> Source: https://github.com/DiceGang/dicectf-2023-challenges/blob/938afcc0a09a2bebedd5d1c18d13b363ff1d54c7/pwn/dicer-visor/src/src/main.c
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `general`
**Platform:** Dicectf 2023 Challenges
**Difficulty:** 

## Description

include  include  include  include  include  include  include "kernelVM.h"

## Concept

include  include  include  include  include  include  include "kernelVM.h"

## Objective

Use the documented src script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- src
- binary_exploitation

## Phases

### analysis: Review the documented script

include  include  include  include  include  include  include "kernelVM.h"

**Expected:** The script's inputs and assumptions match the target.

### exploitation: src

Run the documented src script with challenge-specific values.

```c
#include 
#include 
#include 
#include 
#include 
#include 

#include "kernelVM.h"

int main(int argc, char **argv) {
    setvbuf(stdout, NULL, _IONBF, 0);
    setvbuf(stdin, NULL, _IONBF, 0);
    setvbuf(stderr, NULL, _IONBF, 0);

  if (argc != 3) {
    fprintf(stderr, "Usage: ./dicer-visor  \n");
    return -1;
  }

  printf("Dicer-visor - DiceGang Security Hypervisor\n");
  vm_guest guest;

  guest.kvm_fd = open("/dev/kvm", O_RDWR | O_CLOEXEC);
  if (guest.kvm_fd == -1)
    err(1, "/dev/kvm");

  // Make sure we have the stable version of the API
  int ret = ioctl(guest.kvm_fd, KVM_GET_API_VERSION, NULL);
  if (ret == -1)
    err(1, "KVM_GET_API_VERSION");
  if (ret != 12)
    err(1, "KVM_GET_API_VERSION %d, expected 12", ret);

  init_vm(&guest);
  printf("[*] Created VM\n");

  load_vm(&guest, argv[1], argv[2]);

  printf("[*] Loaded kernel image: %s\n", argv[1]);
  printf("[*] Loaded initrd image: %s\n", argv[2]);
  printf("[*] Starting up VM\n");

  run_vm(&guest);
  cleanup_vm(&guest);

  printf("[*] Exited VM\n");

  return 0;
}
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `DiceGang/dicectf-2023-challenges`
- Path: `pwn/dicer-visor/src/src/main.c`
- Commit: `938afcc0a09a2bebedd5d1c18d13b363ff1d54c7`
- URL: https://github.com/DiceGang/dicectf-2023-challenges/blob/938afcc0a09a2bebedd5d1c18d13b363ff1d54c7/pwn/dicer-visor/src/src/main.c

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
