# birdloader

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-02D2C617269DE00A`
> Repository: downunderctf/Challenges_2024_Public
> Original path: hardware/birdloader/solve/WRITEUP.md
> Source: https://github.com/downunderctf/Challenges_2024_Public/blob/f2797a33d8f5851508f37e854afceedf85eee8a3/hardware/birdloader/solve/WRITEUP.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Challenges 2024 Public
**Difficulty:** 

## Description

birdloader ============ Password comparison on the device is performed with strcmp, in between the output lines "Checking...\r\n" and "Incorrect PIN.". Since the device is running on an 8-bit microcontroller, and is clocked at 8MHz (compared to the RP2040's 125MHz), and we are directly connected, we should be in a great position to observe a timing side-channel caused by this non-constant-time comparison. A byte of UART data consisits of a Start Bit (0), 8 data bits (LSB first), and a Stop Bit (1). For the most precise measurement, we wish to measure the time from the start of "\n"'s Stop Bit to the start of "I"'s Start Bit: This time is nominally 1s/9600 = 104μs, but can stretch indefinitely depending on how much computation is performed between byte transmissions. Since the MSB of "\n" is 0, we will always have a rising edge at the start of the stop bit. The RP2040 allows us to configu

## Concept

birdloader ============ Password comparison on the device is performed with strcmp, in between the output lines "Checking...\r\n" and "Incorrect PIN.". Since the device is running on an 8-bit microcontroller, and is clocked at 8MHz (compared to the RP2040's 125MHz), and we are directly connected, we should be in a great position to observe a timing side-channel caused by this non-constant-time comparison. A byte of UART data consisits of a Start Bit (0), 8 data bits (LSB first), and a Stop Bit (1). For the most precise measurement, we wish to measure the time from the start of "\n"'s Stop Bit to the start of "I"'s Start Bit: This time is nominally 1s/9600 = 104μs, but can stretch indefinitely depending on how much computation is performed between byte transmissions. Since the MSB of "\n" is 0, we will always have a rising edge at the start of the stop bit. The RP2040 allows us to configu

## Objective

Reproduce the documented solution for birdloader and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```c
void gpio_interrupt(uint gpio, uint32_t event_mask) {
	times[times_i++] = systick_hw->cvr;
}
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

Documented artifact:
.          .          \r         \n         I
   ________   ________   ________   ________   ________
  0011101001 0011101001 0101100001 0010100001 0100100101
                                            ^ ^
1 span: 1  1   3-- 1  1  1 2-    1   1 1    | |
0 span:  2-  2-   1 2-  1 1    4   2- 1 4---| |
                                            | End of time measured
                                            |
                                            Start of time measured

## Source

- Repository: `downunderctf/Challenges_2024_Public`
- Path: `hardware/birdloader/solve/WRITEUP.md`
- Commit: `f2797a33d8f5851508f37e854afceedf85eee8a3`
- URL: https://github.com/downunderctf/Challenges_2024_Public/blob/f2797a33d8f5851508f37e854afceedf85eee8a3/hardware/birdloader/solve/WRITEUP.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
