# swiftpasswordmanager clickme

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-F60EFF0596238498`
> Repository: downunderctf/Challenges_2025_Public
> Original path: rev/swiftpasswordmanager-clickme/solve/WRITEUP.md
> Source: https://github.com/downunderctf/Challenges_2025_Public/blob/f423ae945ddb8370bbb4ca86c425dd8b9ed6a33b/rev/swiftpasswordmanager-clickme/solve/WRITEUP.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `dynamic_analysis`
**Platform:** Challenges 2025 Public
**Difficulty:** 

## Description

The Flag button is disabled through the call to View.disabled(). We can hook this function to change its behaviour to prevent the button from being disabled. Running the binary under gdb using the hook.gdb script will disable the disabling of the button and make it clickable. Clicking the Flag button reveals the flag in a popup. hook.gdb:

## Concept

The Flag button is disabled through the call to View.disabled(). We can hook this function to change its behaviour to prevent the button from being disabled. Running the binary under gdb using the hook.gdb script will disable the disabling of the button and make it clickable. Clicking the Flag button reveals the flag in a popup. hook.gdb:

## Objective

Reproduce the documented solution for swiftpasswordmanager clickme and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2

## Tools

gdb

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

**Expected:** $ nm -gU swiftpasswordmanager  | rg -i disabled
00000000002a28e0 T $s12SwiftCrossUI4ViewPAAE8disabledyQrSbF
00000000005ddc2c D $s12SwiftCrossUI4ViewPAAE8disabledyQrSbFQOMQ

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

Documented artifact:
break $s12SwiftCrossUI4ViewPAAE8disabledyQrSbF
commands
    set $rdi = 0
    continue
end
run

## Source

- Repository: `downunderctf/Challenges_2025_Public`
- Path: `rev/swiftpasswordmanager-clickme/solve/WRITEUP.md`
- Commit: `f423ae945ddb8370bbb4ca86c425dd8b9ed6a33b`
- URL: https://github.com/downunderctf/Challenges_2025_Public/blob/f423ae945ddb8370bbb4ca86c425dd8b9ed6a33b/rev/swiftpasswordmanager-clickme/solve/WRITEUP.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
