# CTF Reverse - Competition-Specific Patterns (Part 3) - ESP32/Xtensa Firmware Reversing with ROM Symbol Map (Insomni'hack 2017)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-DBDB359DF846F135`
> Repository: ljagiello/ctf-skills
> Original path: ctf-reverse/patterns-ctf-3.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-reverse/patterns-ctf-3.md#esp32xtensa-firmware-reversing-with-rom-symbol-map-insomnihack-2017
> License: MIT
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** CTF Skills
**Difficulty:** 

## Description

(Internet of Fail): ESP32 firmware (Xtensa architecture) with no native IDA support. Use radare2 with the ESP32 ROM linker script (esp32.rom.ld) to map function addresses to names. Cross-reference with public ESP32 HTTP server source code to identify the password-checking logic, composed of ~20 conditional XOR functions operating on a global state variable.

## Concept

Apply the documented ESP32/Xtensa Firmware Reversing with ROM Symbol Map (Insomni'hack 2017) technique when a challenge shows the same pattern.

## Objective

Apply the documented ESP32/Xtensa Firmware Reversing with ROM Symbol Map (Insomni'hack 2017) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- (Internet of Fail): ESP32 firmware (Xtensa architecture) with no native IDA support. Use radare2 with the ESP32 ROM linker script (esp32.rom.ld) to map function addresses to names.
- ESP32/Xtensa Firmware Reversing with ROM Symbol Map (Insomni'hack 2017)

## Tools

radare2

## Phases

### analysis: Recognize ESP32/Xtensa Firmware Reversing with ROM Symbol Map (Insomni'hack 2017)

(Internet of Fail): ESP32 firmware (Xtensa architecture) with no native IDA support. Use radare2 with the ESP32 ROM linker script (esp32.rom.ld) to map function addresses to names. Cross-reference with public ESP32 HTTP server source code to identify the password-checking logic, composed of ~20 conditional XOR functions operating on a global state variable.

### exploitation: ESP32/Xtensa Firmware Reversing with ROM Symbol Map (Insomni'hack 2017)

Apply the documented esp32/xtensa firmware reversing with rom symbol map (insomni'hack 2017) technique with challenge-specific parameters and inspect the result.

```bash
# Load ESP32 firmware in radare2
r2 -a xtensa -b 32 firmware.bin

# Apply ROM symbol map from ESP-IDF
# esp32.rom.ld maps addresses like:
# 0x40000000 = ets_printf
# 0x400013A0 = cache_Read_Enable
# Load as flags: . esp32.rom.ld.r2

# Identify HTTP request handler by cross-referencing
# with esp-idf/examples/protocols/http_server
# Look for URI handler registration patterns
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-reverse/patterns-ctf-3.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-reverse/patterns-ctf-3.md#esp32xtensa-firmware-reversing-with-rom-symbol-map-insomnihack-2017

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
