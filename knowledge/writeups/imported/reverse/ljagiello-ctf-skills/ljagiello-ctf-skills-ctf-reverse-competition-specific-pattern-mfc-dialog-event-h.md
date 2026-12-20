# CTF Reverse - Competition-Specific Patterns (Part 3) - MFC Dialog Event Handler Location (WhiteHat 2015)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-B6AAF33C3FCCCC6F`
> Repository: ljagiello/ctf-skills
> Original path: ctf-reverse/patterns-ctf-3.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-reverse/patterns-ctf-3.md#mfc-dialog-event-handler-location-whitehat-2015
> License: MIT
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `dynamic_analysis`
**Platform:** CTF Skills
**Difficulty:** 

## Description

To find event handlers in MFC (Microsoft Foundation Class) applications:

## Concept

Apply the documented MFC Dialog Event Handler Location (WhiteHat 2015) technique when a challenge shows the same pattern.

## Objective

Apply the documented MFC Dialog Event Handler Location (WhiteHat 2015) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed.

## Indicators

- To find event handlers in MFC (Microsoft Foundation Class) applications:
- MFC Dialog Event Handler Location (WhiteHat 2015)

## Tools

x64dbg

## Phases

### analysis: Recognize MFC Dialog Event Handler Location (WhiteHat 2015)

To find event handlers in MFC (Microsoft Foundation Class) applications:

### exploitation: MFC Dialog Event Handler Location (WhiteHat 2015)

Apply the documented mfc dialog event handler location (whitehat 2015) technique with challenge-specific parameters and inspect the result.

```asm
# WinDbg/x64dbg:
bp user32!SendMessageW ".if (poi(@esp+8)==0x111) {} .else {gc}"
# Or in IDA: find cross-references to AFX_MSGMAP_ENTRY structures
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-reverse/patterns-ctf-3.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-reverse/patterns-ctf-3.md#mfc-dialog-event-handler-location-whitehat-2015

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
