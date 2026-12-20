# Cracking the Orion Trail: How We Reverse-Engineered the SAINTCON 2026 Badge

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-51903961B3ABE0F2`
> Repository: BrainVirus/SAINTCON2026-BadgeHack
> Original path: SAINTCON2026_BADGE_STORY.md
> Source: https://github.com/BrainVirus/SAINTCON2026-BadgeHack/blob/49373526e00e386a447698b4debd95974f020578/SAINTCON2026_BADGE_STORY.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** SAINTCON 2026 BADGE STORY.md
**Difficulty:** 

## Description

Every good badge hack starts the same way: you plug a USB-C cable into the badge, run a quick device check on Linux, and wait to see what talks back. Up popped a Raspberry Pi Pico 2—an ARM Cortex-M33 RP2350 microcontroller—exposing a USB serial console at /dev/ttyACM0. When we opened a terminal and hit Enter, the badge greeted us with an ASCII starfield banner, a cryptic string at the top (DV+HTSB+DJOGY), and a simple command prompt: Right away, we noticed a quirk: if you pasted a batch of commands into the serial port all at once, the badge ignored almost all of them. Why? As we later confirmed in the firmware, the badge's main game loop only polls the USB serial buffer once per video frame

## Concept

Every good badge hack starts the same way: you plug a USB-C cable into the badge, run a quick device check on Linux, and wait to see what talks back. Up popped a Raspberry Pi Pico 2—an ARM Cortex-M33 RP2350 microcontroller—exposing a USB serial console at /dev/ttyACM0. When we opened a terminal and hit Enter, the badge greeted us with an ASCII starfield banner, a cryptic string at the top (DV+HTSB+DJOGY), and a simple command prompt: Right away, we noticed a quirk: if you pasted a batch of commands into the serial port all at once, the badge ignored almost all of them. Why? As we later confirmed in the firmware, the badge's main game loop only polls the USB serial buffer once per video frame

## Objective

Reproduce the documented solution for Cracking the Orion Trail: How We Reverse-Engineered the SAINTCON 2026 Badge and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Act I: First Contact & The 85 Hz Speed Limit
- Reversing `FLAG 2` (Enter Professor Plum)
- Act V: `"PlumProf"` and the 64-Bit Hash Table
- Epilogue: Watching the Board Light Up

## Tools

python, strings

## Phases

### analysis: Act I: First Contact & The 85 Hz Speed Limit

Every good badge hack starts the same way: you plug a USB-C cable into the badge, run a quick device check on Linux, and wait to see what talks back. Up popped a Raspberry Pi Pico 2—an ARM Cortex-M33 RP2350 microcontroller—exposing a USB serial console at /dev/ttyACM0. When we opened a terminal and hit Enter, the badge greeted us with an ASCII starfield banner, a cryptic string at the top (DV+HTSB+DJOGY), and a simple command prompt: Right away, we noticed a quirk: if you pasted a batch of comma

**Expected:** > HELP
Commands: HANDLE , UNLOCK , IDENT
...
> HANDLE BrainVirus
Your new handle is "BrainVirus"

### flag_recovery: Reversing `FLAG 2` (Enter Professor Plum)

Next, we looked at the FLAG 2 branch (0x1001033a). Before doing anything, it reads the first 4 bytes of the badge's onboard I2C EEPROM and compares them against the string "PLUM". If that header isn't there, it prints Flag: INVALID. But what if the "PLUM" header *is* there? The code loads a 21-byte scrambled byte array from flash offset 0x280bc and runs a tight Thumb-2 decryption loop over each byte b at index i: Running those 21 bytes through a 5-line Python script decoded FLAG 2 on the spot: {

```python
x = ((b ^ i ^ 0xA5) + 3 * i) & 0xFF
char = ((x > 5)) & 0xFF  # 3-bit left rotate
```

### analysis: Act V: `"PlumProf"` and the 64-Bit Hash Table

To find out, we disassembled the UNLOCK validator function at 0x1000e0d0. And there was the plot twist: The remaining 23 codes aren't stored in the firmware at all. Instead, when you type UNLOCK , the badge: 1. Measures the length of your string. 2. Loads a 64-bit seed from 0x1000e180: 0x506c756d and 0x50726f66. In ASCII, that spells "PlumProf"—Professor Plum strikes again! 3. Passes your string and the "PlumProf" seed into a custom 64-bit xxHash-inspired mixing function at 0x10010a9c. 4. Loops

```python
def badge_hash64(data: bytes, seed: int = 0x50726f66506c756d) -> int:
    MASK64 = 0xFFFFFFFFFFFFFFFF
    h = (seed ^ 0x85ebca77c2b2ae63) & MASK64
    # ... 8-byte chunk mixing + tail bytes + 4-stage avalanche finalizer ...
```

**Expected:** outputs against the 30 64-bit numbers in the firmware's .

### analysis: Epilogue: Watching the Board Light Up

We wrote one final script to feed all 30 UNLOCK codes sequentially over /dev/ttyACM0 into the live badge. One after another, UNLOCK: OK cascaded down the terminal as the badge flashed bright purple and wrote the completed bitmask to its I2C EEPROM. And as the last achievement unlocked, we noticed the 9 addressable WS2812 RGB LEDs on the front of the badge were suddenly spinning at warp speed. When we checked the LED timer code at 0x10010624, we found one last Easter egg left by the badge creator

```c
int delay_ms = 170 - (5 * get_achievement_count());
```

## Source

- Repository: `BrainVirus/SAINTCON2026-BadgeHack`
- Path: `SAINTCON2026_BADGE_STORY.md`
- Commit: `49373526e00e386a447698b4debd95974f020578`
- URL: https://github.com/BrainVirus/SAINTCON2026-BadgeHack/blob/49373526e00e386a447698b4debd95974f020578/SAINTCON2026_BADGE_STORY.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
