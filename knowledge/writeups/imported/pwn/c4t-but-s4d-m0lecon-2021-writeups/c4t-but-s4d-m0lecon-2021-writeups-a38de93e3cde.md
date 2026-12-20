# Little Alchemy

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-39F31926A5417110`
> Repository: C4T-BuT-S4D/m0leCon-2021-writeups
> Original path: pwn/Little-Alchemy/README.md
> Source: https://github.com/C4T-BuT-S4D/m0leCon-2021-writeups/blob/006d5729cbe09da71fe07346b7fcaa90d97010fd/pwn/Little-Alchemy/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `mitigations`
**Platform:** Unknown
**Difficulty:** 

## Description

1) Create Element 2) Create ComposedElement with one parent -1 3) Create ComposedElement 4) Change name of ComposedElement from step 3 to AAAAAAAAAAAAAAAAAAAAAAAAX 5) Copy it's name to first Element 6) Delete ComposedElement from step 2. You can find exploit in sploit.py The flag is <REDACTED_FLAG>.

## Concept

1) Create Element 2) Create ComposedElement with one parent -1 3) Create ComposedElement 4) Change name of ComposedElement from step 3 to AAAAAAAAAAAAAAAAAAAAAAAAX 5) Copy it's name to first Element 6) Delete ComposedElement from step 2. You can find exploit in sploit.py The flag is <REDACTED_FLAG>.

## Objective

Reproduce the documented solution for Little Alchemy and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3

## Tools

gdb, file, ida

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

Documented artifact:
Operations: [1]->Create_element [2]->Print_element [3]->Print_all [4]->Edit_element [5]->Delete_element [6]->Copy_name [7]->Exit
>

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```c
__int64 __fastcall Element::customizeName(Element *this)
{
  return std::operator>>>(&std::cin, this->name);
}
```

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

```c
if ( v15 )
    (*((void (__fastcall **)(Element *))v15->virtual_destr_ptr + 1))(v15);
```

## Source

- Repository: `C4T-BuT-S4D/m0leCon-2021-writeups`
- Path: `pwn/Little-Alchemy/README.md`
- Commit: `006d5729cbe09da71fe07346b7fcaa90d97010fd`
- URL: https://github.com/C4T-BuT-S4D/m0leCon-2021-writeups/blob/006d5729cbe09da71fe07346b7fcaa90d97010fd/pwn/Little-Alchemy/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
