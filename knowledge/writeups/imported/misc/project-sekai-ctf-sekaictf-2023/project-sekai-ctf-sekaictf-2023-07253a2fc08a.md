# AUTHOR NOTES

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-8FFC4A9B62C25B7B`
> Repository: project-sekai-ctf/sekaictf-2023
> Original path: misc/a-letter-from-the-human-resource-management/solution/AUTHOR-NOTES.md
> Source: https://github.com/project-sekai-ctf/sekaictf-2023/blob/4dc0f1fb2836c64b3a502e2538ba32530996b8c9/misc/a-letter-from-the-human-resource-management/solution/AUTHOR-NOTES.md
> License: GPL
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Sekaictf 2023
**Difficulty:** 

## Description

All sorts of hint in the question suggests that this is a piece of source code for the Human Resource Machine Assembly language. Comments in the code shows that the input is the flag in ASCII integers. The code performs an XOR of the input and the sequence [75, 70, 65, ..., 0] and compare them with the data on the floor. If all values match, "check mark” will be sent to output, otherwise “cross” will be sent. Values in the memory (floor) are written on the labels. The code implements a logic similar to the following code: <REDACTED_FLAG>

## Concept

All sorts of hint in the question suggests that this is a piece of source code for the Human Resource Machine Assembly language. Comments in the code shows that the input is the flag in ASCII integers. The code performs an XOR of the input and the sequence [75, 70, 65, ..., 0] and compare them with the data on the floor. If all values match, "check mark” will be sent to output, otherwise “cross” will be sent. Values in the memory (floor) are written on the labels. The code implements a logic similar to the following code: <REDACTED_FLAG>

## Objective

Reproduce the documented solution for AUTHOR NOTES and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Phases

### exploitation: Solution

All sorts of hint in the question suggests that this is a piece of source code for the Human Resource Machine Assembly language. Comments in the code shows that the input is the flag in ASCII integers. The code performs an XOR of the input and the sequence [75, 70, 65, ..., 0] and compare them with the data on the floor. If all values match, "check mark” will be sent to output, otherwise “cross” will be sent. Values in the memory (floor) are written on the labels. The code implements a logic sim

```py
floor = [...]
counter = 21
multiplier = 18
wrong = 24
correct = 23

while floor[counter]: 
    a = floor[counter] * floor[multiplier]
    b = inbox()
    if a ^ b != floor[floor[counter]]:
        outbox(floor[wrong])
        exit()
    floor[counter] -= 1
outbox(floor[correct])
```

**Expected:** shows that the input is the flag in ASCII integers.

## Source

- Repository: `project-sekai-ctf/sekaictf-2023`
- Path: `misc/a-letter-from-the-human-resource-management/solution/AUTHOR-NOTES.md`
- Commit: `4dc0f1fb2836c64b3a502e2538ba32530996b8c9`
- URL: https://github.com/project-sekai-ctf/sekaictf-2023/blob/4dc0f1fb2836c64b3a502e2538ba32530996b8c9/misc/a-letter-from-the-human-resource-management/solution/AUTHOR-NOTES.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
