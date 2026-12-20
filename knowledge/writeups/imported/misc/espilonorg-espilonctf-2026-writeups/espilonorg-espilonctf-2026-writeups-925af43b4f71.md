# Glitch The Wired

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-2B4780C7C3D5A582`
> Repository: EspilonOrg/EspilonCTF-2026-Writeups
> Original path: Hardware/Glitch_The_Wired/README.md
> Source: https://github.com/EspilonOrg/EspilonCTF-2026-Writeups/blob/23430d6c1e622139d47cd4e4a7b1ec588f711588/Hardware/Glitch_The_Wired/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** medium

## Description

A WIRED-MED secure boot module is exposed on the lab bench. You have access to the power rail and can inject voltage glitches to disrupt the boot process. Find the right timing window to bypass signature verification and access the hidden debug console. Glitch Lab: tcp/:3700 Format: ESPILON{...}

## Concept

Voltage glitching: Briefly disrupting the power supply causes the CPU to skip one or more instructions, potentially jumping over security checks Secure boot bypass: The signature verification function is skipped entirely when the glitch lands in its execution window Timing precision: The glitch must overlap with the target operation. Too early or too late misses the window. The SIG_VERIFY window is only 200 cycles wide. Width matters: The fault pulse must be long enough to corrupt execution but short enough that the regulator does not detect a brown-out and reset the chip

## Objective

Reproduce the documented solution for Glitch The Wired and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Step 2 — Observe the boot sequence
- Step 3 — Configure glitch parameters
- Step 4 — Arm and trigger
- Step 5 — Read the maintenance token

## Tools

netcat, python, git

## Phases

### analysis: Step 2 — Observe the boot sequence

The output lists boot phases with their cycle ranges: The signature verification phase runs between cycles 3200 and 3400.

Documented artifact:
ROM_INIT      [0      – 1000]
BOOTLOADER    [1000   – 2000]
LOAD_FIRMWARE [2000   – 3200]
SIG_VERIFY    [3200   – 3400]   <-- target
LAUNCH_KERNEL [3400   – 5000]

**Expected:** observe

### analysis: Step 3 — Configure glitch parameters

Target the middle of the SIG_VERIFY window with a width of 20 cycles: The width must be in the range 10–30 cycles: Too short: transient recovery, CPU resumes normally Too wide: brown-out, system crashes

**Expected:** set_delay 3300
set_width 20

### analysis: Step 4 — Arm and trigger

If the timing is correct, the boot log shows:

**Expected:** arm
trigger
...
ROM_INIT      ......... OK
BOOTLOADER    ......... OK
LOAD_FIRMWARE ......... OK
SIG_VERIFY    ......... SKIPPED  <-- glitch worked
LAUNCH_KERNEL ......... OK
[DEBUG SHELL ACTIVATED]

### analysis: Step 5 — Read the maintenance token

The debug console outputs the maintenance token containing the flag.

**Expected:** read_console

## Source

- Repository: `EspilonOrg/EspilonCTF-2026-Writeups`
- Path: `Hardware/Glitch_The_Wired/README.md`
- Commit: `23430d6c1e622139d47cd4e4a7b1ec588f711588`
- URL: https://github.com/EspilonOrg/EspilonCTF-2026-Writeups/blob/23430d6c1e622139d47cd4e4a7b1ec588f711588/Hardware/Glitch_The_Wired/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
