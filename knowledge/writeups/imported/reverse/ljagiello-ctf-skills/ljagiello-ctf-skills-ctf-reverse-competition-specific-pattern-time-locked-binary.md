# CTF Reverse - Competition-Specific Patterns (Part 3) - Time-Locked Binary with Date-Based Key (Hack.lu 2017)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-10F1E0C500F1CF87`
> Repository: ljagiello/ctf-skills
> Original path: ctf-reverse/patterns-ctf-3.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-reverse/patterns-ctf-3.md#time-locked-binary-with-date-based-key-hacklu-2017
> License: MIT
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** CTF Skills
**Difficulty:** 

## Description

Binary reads the system date and only executes correctly on a specific date (e.g., December 21, 2012). The date constant appears in the binary as a Unix timestamp or structured date comparison.

## Concept

Apply the documented Time-Locked Binary with Date-Based Key (Hack.lu 2017) technique when a challenge shows the same pattern.

## Objective

Apply the documented Time-Locked Binary with Date-Based Key (Hack.lu 2017) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- Binary reads the system date and only executes correctly on a specific date (e.g., December 21, 2012). The date constant appears in the binary as a Unix timestamp or structured dat
- Time-Locked Binary with Date-Based Key (Hack.lu 2017)

## Tools

ghidra

## Phases

### analysis: Recognize Time-Locked Binary with Date-Based Key (Hack.lu 2017)

Binary reads the system date and only executes correctly on a specific date (e.g., December 21, 2012). The date constant appears in the binary as a Unix timestamp or structured date comparison.

### exploitation: Time-Locked Binary with Date-Based Key (Hack.lu 2017)

Apply the documented time-locked binary with date-based key (hack.lu 2017) technique with challenge-specific parameters and inspect the result.

```bash
# Set system clock to the required date
sudo date -s "2012-12-21 00:00:00"
./binary

# Or use faketime to avoid system-wide change
LD_PRELOAD=/usr/lib/faketime/libfaketime.so.1 FAKETIME="2012-12-21 00:00:00" ./binary

# Restore system time afterward
sudo ntpdate pool.ntp.org
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-reverse/patterns-ctf-3.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-reverse/patterns-ctf-3.md#time-locked-binary-with-date-based-key-hacklu-2017

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
