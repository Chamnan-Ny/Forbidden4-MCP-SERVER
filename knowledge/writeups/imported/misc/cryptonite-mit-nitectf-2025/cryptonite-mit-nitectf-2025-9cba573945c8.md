# Memlock Solution

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-C284A45331A6898D`
> Repository: Cryptonite-MIT/niteCTF-2025
> Original path: hardware/memlock/solution/README.md
> Source: https://github.com/Cryptonite-MIT/niteCTF-2025/blob/4843a9002bdabb7897a5a3d6ec8e225999dabf55/hardware/memlock/solution/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** NiteCTF 2025
**Difficulty:** 

## Description

[1] STM32F405 datasheet [2] STM32F405 Reference Manual [3] ARM v7-M Reference Manual

## Concept

[1] STM32F405 datasheet [2] STM32F405 Reference Manual [3] ARM v7-M Reference Manual

## Objective

Reproduce the documented solution for Memlock Solution and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- First Layer
- First Layer (command 2)
- First Layer (command 3)
- Second Layer

## Tools

file, ghidra

## Phases

### analysis: First Layer

To obtain the index, we find the interrupt number and subtract it by 16, to obtain 6. Now, it sets PA0-PA7 to transformed index value. Then the following conditional is introduced, Since the LSB of EXTI_PR is 1 (pending interrupt is set), the mask XORed with R8 (the current byte in buffer), used to obtain R12, is 0x5C throughout the operation. Obtain a 2 bit operation selector from index LSB and interrupt active bit and store it in R0. Here since the interrupt is active (1), and R9=6 which is ev

Documented artifact:
R5 = NVIC_ICSR & 0xFF
R9 = (R5 - 0x10) & 0xFF

### analysis: First Layer (command 2)

To obtain the index, we find the interrupt number and subtract it by 16, to obtain 6. Now, it sets PA0-PA7 to transformed index value. Then the following conditional is introduced, Since the LSB of EXTI_PR is 1 (pending interrupt is set), the mask XORed with R8 (the current byte in buffer), used to obtain R12, is 0x5C throughout the operation. Obtain a 2 bit operation selector from index LSB and interrupt active bit and store it in R0. Here since the interrupt is active (1), and R9=6 which is ev

Documented artifact:
R7 = EXTI_PR & 1
if (R7 == 0): 
	mask = 0xC3 
else: 
	mask = 0x5C 
R12 = R8 ^ mask

### analysis: First Layer (command 3)

To obtain the index, we find the interrupt number and subtract it by 16, to obtain 6. Now, it sets PA0-PA7 to transformed index value. Then the following conditional is introduced, Since the LSB of EXTI_PR is 1 (pending interrupt is set), the mask XORed with R8 (the current byte in buffer), used to obtain R12, is 0x5C throughout the operation. Obtain a 2 bit operation selector from index LSB and interrupt active bit and store it in R0. Here since the interrupt is active (1), and R9=6 which is ev

Documented artifact:
R4 = (NVIC_IABR0 >> R9) & 1
R0 = (R9 & 1) | (R4 << 1)

GPIOB_ODR = (GPIOB_ODR & ~0xFF) | R12

sub_800005C(R0)

### analysis: Second Layer

The first byte result output at GPIOC_IDR is used as an input for the next loop's GPIOA_ODR. As R9 is 6, GPIOB_ODR is changed to the GPIOB_ODR saved at R3 at the start of the iteration XORed with 0x30. sub_800005C is a helper function that controls the MUX select lines by clearing bits and then setting the values from R0(represents operation to be selected) into GPIOB_ODR register at bits 8 and 9. So in the second layer, the XOR operation is selected. sub_8000074 is another helper function that

Documented artifact:
alu_result_1 = GPIOC_IDR
GPIOA_ODR = alu_result_1
   
intermediate = saved_GPIOB ^ (R9 << 3)
GPIOB_ODR = intermediate & 0xFF
   
sub_800005C(0)

**Expected:** output at GPIOC_IDR is used as an input for the next loop's GPIOA_ODR.

### analysis: Third Layer

Similar to the previous layer, the result of the second layer is used as input for the third layer at GPIOA_ODR. Then the GPIOB_ODR Finally the operation is decided to be a subtraction (10 in binary) as the EXTI_PR LSB (1) will always be equal to NVIC_IABR0 which is also 1 (interrupt is active). Otherwise, addition operation would have take place.

Documented artifact:
alu_result_2 = GPIOC_IDR
GPIOA_ODR = alu_result_2
   
GPIOB_ODR = (R5 ^ 0x55) & 0xFF
   
if (R7 == R4):
    operation = 2
else:
    operation = 1
   
   sub_800005C(operation)

### exploitation: Bit Banding & Recovery

ARM Cortex M4 based STM32 have a memory aliasing feature called bit banding (Pg 68, [2]). Each bit in a bitband region can be accessed as a full 32 bit word in an "alias region". The alias address being written to is derived using the formula as follows: alias_addr = alias_base + (byte_offset × 32) + (bit_number × 4) So basically the 256 bytes being written in this case, point us to a total of 256/8=32 bytes of relevance we need to look into.

Documented artifact:
final_byte = GPIOC_IDR & 0xFF
   
for bit in range(8):
    output_buffer[R6 + bit*4] = (final_byte >> bit) & 1
R6 += 8

if (R6 != 0x8800900):
       goto next_byte

## Source

- Repository: `Cryptonite-MIT/niteCTF-2025`
- Path: `hardware/memlock/solution/README.md`
- Commit: `4843a9002bdabb7897a5a3d6ec8e225999dabf55`
- URL: https://github.com/Cryptonite-MIT/niteCTF-2025/blob/4843a9002bdabb7897a5a3d6ec8e225999dabf55/hardware/memlock/solution/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
