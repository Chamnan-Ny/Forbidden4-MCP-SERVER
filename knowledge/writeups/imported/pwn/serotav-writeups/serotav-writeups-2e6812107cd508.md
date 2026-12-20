# Overview - Back to the challenge

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-42056C1E1F717E82`
> Repository: Serotav/Writeups
> Original path: writeups/lua-efi.md
> Source: https://github.com/Serotav/Writeups/blob/0c3be320dd47fb3351ed3682be93ef15836890bc/writeups/lua-efi.md#back-to-the-challenge
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `mitigations`
**Platform:** CTF Skills
**Difficulty:** 

## Description

Allright, with the UEFI lore drop out of the way, let's get back to the main quest. By examining the provide files we can see that the author threw in some custom patches for this chall. They added ASLR to UEFI because by default it's not a thing. The Lua interpreter also got some tweaks, but they don't look relevant for the challenge.

## Concept

Allright, with the UEFI lore drop out of the way, let's get back to the main quest. By examining the provide files we can see that the author threw in some custom patches for this chall. They added ASLR to UEFI because by default it's not a thing. The Lua interpreter also got some tweaks, but they don't look relevant for the challenge.

## Objective

Apply the documented Back to the challenge technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently reproduced or executed in a challenge environment.

## Indicators

- Allright, with the UEFI lore drop out of the way, let's get back to the main quest. By examining the provide files we can see that the author threw in some custom patches for this
- Back to the challenge

## Tools

python, gdb, file

## Phases

### analysis: Recognize Back to the challenge

Allright, with the UEFI lore drop out of the way, let's get back to the main quest. By examining the provide files we can see that the author threw in some custom patches for this chall. They added ASLR to UEFI because by default it's not a thing. The Lua interpreter also got some tweaks, but they don't look relevant for the challenge.

### exploitation: Back to the challenge

Apply the documented back to the challenge technique with challenge-specific parameters and inspect the result.

```bash
-debugcon file:edk2debug.log \
-global isa-debugcon.iobase=0x402
```

### analysis: Back to the challenge (implementation 2)

Apply the documented back to the challenge technique with challenge-specific parameters and inspect the result.

```python
import gdb
import os

class AddAllSymbols(gdb.Command):
    def __init__ (self):
        super (AddAllSymbols, self).__init__ ('add-all-symbols',
            gdb.COMMAND_OBSCURE, gdb.COMPLETE_NONE, True)

    def invoke(self, args, from_tty):
        print('Adding symbols for all EFI drivers...')

        with open('run/edk2debug.log', 'r') as f:
            for line in f:
                if line.startswith('Loading SMM driver at'):
                    line = line.split()
                    base = line[4]
                elif line.startswith('Loading driver at') or line.startswith('Loading PEIM at'):
                    line = line.split()
                    base = line[3]
                else:
                    continue

                path = 'edk2_artifacts/' + line[-1].replace('.efi', '.debug')
                if os.path.isfile(path):
                    gdb.execute('add-symbol-file ' + path + ' -readnow -o ' + base)

AddAllSymbols()
```

### analysis: Back to the challenge (implementation 3)

Apply the documented back to the challenge technique with challenge-specific parameters and inspect the result.

Documented artifact:
target remote :1234
source add_debug.py
c
add-all-symbols

## Source

- Repository: `Serotav/Writeups`
- Path: `writeups/lua-efi.md`
- Commit: `0c3be320dd47fb3351ed3682be93ef15836890bc`
- URL: https://github.com/Serotav/Writeups/blob/0c3be320dd47fb3351ed3682be93ef15836890bc/writeups/lua-efi.md#back-to-the-challenge
- Source: https://github.com/Serotav/Writeups/blob/0c3be320dd47fb3351ed3682be93ef15836890bc/writeups/lua-efi.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
