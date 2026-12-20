# Retro Mania

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-45425B38AA3B8ECA`
> Repository: TowerofHanoi/ToH-CTF-2025-Challenges
> Original path: rev/rev-retro-mania/writeup/writeup.md
> Source: https://github.com/TowerofHanoi/ToH-CTF-2025-Challenges/blob/c1e728b67ba618447b38bc69a53f81cfa64cd274/rev/rev-retro-mania/writeup/writeup.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `dynamic_analysis`
**Platform:** ToH CTF 2025 Challenges
**Difficulty:** 

## Description

You are presented with a GBA ROM file that includes an anti-piracy check. Solve the sequence checker to retrieve the flag. Basically, it is a traditional crackme challenge.

## Concept

Let's load the ROM into an emulator (like mGBA) to see what happens. Upon launching the game, we're greeted with a title screen, telling us to press Start to begin. This is not just a nostalgic trip; it also sets the stage for the anti-piracy check that follows. The game saves the index of the frame where the player pressed Start, which will be used for "randomization" later. After pressing start, we meet John the Genie, a friendly character who asks us for proof that we own the game. He prompts us to open a page from the game manual, which contains a unique symbolic code. As I mentioned before, the requested page is "randomized" based on the frame index where we pressed Start. In fact, when

## Objective

Reproduce the documented solution for Retro Mania and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Analysis
- Analysis (command 2)
- Solution
- Solution (command 2)

## Tools

gdb, file, john, z3

## Phases

### analysis: Analysis

Let's load the ROM into an emulator (like mGBA) to see what happens. Upon launching the game, we're greeted with a title screen, telling us to press Start to begin. This is not just a nostalgic trip; it also sets the stage for the anti-piracy check that follows. The game saves the index of the frame where the player pressed Start, which will be used for "randomization" later. After pressing start, we meet John the Genie, a friendly character who asks us for proof that we own the game. He prompts

```c
unsigned int pageIndex = num_frames_start_press % 8;
unsigned int randomizedPage = possible_pages[pageIndex];
char randomizedPageStr[3];
sprintf(randomizedPageStr, "%d", randomizedPage);

tte_erase_line();

tte_set_pos(10, 5);
tte_write("Go get the manual and enter the code on page ");
tte_write(randomizedPageStr);
```

### analysis: Analysis (command 2)

Let's load the ROM into an emulator (like mGBA) to see what happens. Upon launching the game, we're greeted with a title screen, telling us to press Start to begin. This is not just a nostalgic trip; it also sets the stage for the anti-piracy check that follows. The game saves the index of the frame where the player pressed Start, which will be used for "randomization" later. After pressing start, we meet John the Genie, a friendly character who asks us for proof that we own the game. He prompts

```c
const unsigned int possible_pages[] = {18,19,21,23,25,33,34,35};
```

### exploitation: Solution

There are many ways to avoid having to reverse the whole ROM. The first is to look around the code for interesting functions. The other is to use the debugger included in most GBA emulators, such as mGBA. I find mGBA particularly handy, since it exposes a GDBServer to which you can connect. If you are used to tools like pwndbg or gef, you will feel right at home. We need to identify two functions: a utility of the sequence checker and the sequence checker itself. The following is the sorce code

```c
char parityCheck(unsigned char block)
{
    unsigned char parity = 0;
    for(int i = 0; i >= 1;
    }
    return parity;
}

bool isLicenceCorrect(const unsigned char* licence, const unsigned char pageNumber)
{
    if(licence[6] > 0b11111 || licence[5] > 0b11111 || licence[4] > 0b11111 || licence[3] > 0b11111 || licence[2] > 0b11111 || licence[1] > 0b11111 || licence[0] > 0b11111)
        return false;

    // Modular multiplication check
    unsigned int numberOne = (licence[6] & 0b10000) >> 4 | licence[2] > 3;
    unsigned char correctParity1 = ((licence[6] & 0b00010) >> 1) ^ flipBit;
    unsigned char correctParity2 = ((licence[6] & 0b00100) >> 2) ^ flipBit;

    if(totalParityGroup1 != correctParity1 || totalParityGroup2 != correctParity2)
        return false;

    // Other arithmetic checks
    if(((licence[0] & licence[2]) != (licence[3] ^ 0x11)) || ((licence[2] & licence[4]) != (licence[5] ^ 0x12)))
        return false;

    if((licence[0] ^ licence[6]) != 0b11111)
        return false;

    // Page check
    if((unsigned int) licence[0] + (unsigned int) licence[1] != pageNumber)
        return false;

    return true;
}
```

**Expected:** outputs the following: This gives us the sequence of indices of symbols to enter in the selector for page 35.

### exploitation: Solution (command 2)

There are many ways to avoid having to reverse the whole ROM. The first is to look around the code for interesting functions. The other is to use the debugger included in most GBA emulators, such as mGBA. I find mGBA particularly handy, since it exposes a GDBServer to which you can connect. If you are used to tools like pwndbg or gef, you will feel right at home. We need to identify two functions: a utility of the sequence checker and the sequence checker itself. The following is the sorce code

```py
import z3
import math
import sys

def pad_zeros(binary_string, desired_length):
    return '0' * (desired_length - len(binary_string)) + binary_string

argc = len(sys.argv)
argv = sys.argv

if argc != 2:
    print(f'Usage: {argv[0]} ')
    sys.exit(1)

try:
    chosen_page = int(argv[1])
except ValueError:
    print(f'Invalid page number: {argv[1]}')
    sys.exit(1)

def compute_parity(bitvec):
    parity = 0
    for i in range(bitvec.size()):
        parity = parity ^ z3.Extract(i, i, bitvec)
    return parity

p = z3.BitVecVal(0xabc, 32)

input = [z3.BitVec(f'x_{i}', 5) for i in range(7)]

# Solve for the seed given random_long = user_input
s = z3.Solver()

for i in range(7):
    s.add(z3.UGE(input[i], 0), z3.ULT(input[i], 26))

most_significant_of_last = z3.Extract(4, 4, input[6])
least_significant_of_last = z3.Extract(0, 0, input[6])

remaining_bits_of_last = z3.Extract(3, 1, input[6])

correct_parity_of_1 = z3.Extract(0, 0, remaining_bits_of_last)
correct_parity_of_2 = z3.Extract(1, 1, remaining_bits_of_last)

flip_bit = z3.Extract(2, 2, remaining_bits_of_last)

# Check that the second number is the modular inverse of the first number
first_number = z3.Concat(input[0], input[1], input[2], most_significant_of_last)
second_number = z3.Concat(input[3], input[4], input[5], least_significant_of_last)

# Zero extension to avoid overflow
first_number = z3.ZeroExt(16, first_number)
second_number = z3.ZeroExt(16, second_number)

product = (first_number * second_number)

s.add((first_number * second_number) % p == 1)

# Check for parity

parity_group_1 = z3.Concat(input[0], input[2], input[4])
parity_group_2 = z3.Concat(input[1], input[3], input[5])

parity_1 = compute_parity(parity_group_1)
parity_2 = compute_parity(parity_group_2)

s.add(parity_1 == correct_parity_of_1 ^ flip_bit)
s.add(parity_2 == correct_parity_of_2 ^ flip_bit)

s.add(input[0] & input[2] == input[3] ^ 0xc171)
s.add(input[2] & input[4] == input[5] ^ 0xa7f2)

# First bit of every element of the input is the opposite of the last bit of the previous element
s.add(input[0] ^ input[6] == z3.BitVecVal(0b11111, 5))

x_0_ext = z3.ZeroExt(3, input[0])
x_1_ext = z3.ZeroExt(3, input[1])

s.add(x_0_ext + x_1_ext == z3.BitVecVal(chosen_page, 8))

count = 0
while s.check() == z3.sat:
    count += 1
    model = s.model()
    # Create a new constraint that blocks the current model
    block = z3.Or([var() != model[var] for var in model])
    s.add(block)
    print('Found a solution')

    for i in range(7):
        print('x_{} = {}'.format(i, model[input[i]]))

    print(f'Sum of first two numbers: {model[input[0]].as_long() + model[input[1]].as_long()}')

    # Print the binary representation of all chunks
    for h in range(7):
        print(f'x_{h} (binary): {pad_zeros(bin(model[input[h]].as_long())[2:],5)}')

    firstNumber_val = model.evaluate(first_number)
    secondNumber_val = model.evaluate(second_number)

    # Convert Z3 BitVecNumRef to int and then to binary string
    firstNumber_bin = pad_zeros(bin(firstNumber_val.as_long())[2:], 16)  # Remove the '0b' prefix
    secondNumber_bin = pad_zeros(bin(secondNumber_val.as_long())[2:], 16)  # Remove the '0b' prefix

    print("firstNumber (binary):", firstNumber_bin)
    print("secondNumber (binary):", secondNumber_bin)

    # Print product of firstNumber and secondNumber
    print("product (binary):", pad_zeros(bin(model.evaluate(product).as_long())[2:], 16))

print(f'\n ->>>  That\'s {count} model{"s" if count > 1 else ""}!')
```

**Expected:** outputs the following: This gives us the sequence of indices of symbols to enter in the selector for page 35.

### exploitation: Solution (command 3)

There are many ways to avoid having to reverse the whole ROM. The first is to look around the code for interesting functions. The other is to use the debugger included in most GBA emulators, such as mGBA. I find mGBA particularly handy, since it exposes a GDBServer to which you can connect. If you are used to tools like pwndbg or gef, you will feel right at home. We need to identify two functions: a utility of the sequence checker and the sequence checker itself. The following is the sorce code

Documented artifact:
Found a solution
x_0 = 14
x_1 = 21
x_2 = 4
x_3 = 21
x_4 = 3
x_5 = 18
x_6 = 17
Sum of first two numbers: 35
x_0 (binary): 01110
x_1 (binary): 10101
x_2 (binary): 00100
x_3 (binary): 10101
x_4 (binary): 00011
x_5 (binary): 10010
x_6 (binary): 10001
firstNumber (binary): 0111010101001001
secondNumber (binary): 1010100011100101
product (binary): 1001101011000001101001001001101

 ->>>  That's 1 model!

**Expected:** outputs the following: This gives us the sequence of indices of symbols to enter in the selector for page 35.

### flag_recovery: Flag Decryption

Once a sequence is entered and verified. The flag is then computed by manipulating the input sequence with values from a lookup table: There are 8 encrypted versions of the flag, one for each page. Even if you force the call to getFlag with a sequence and page number that do not match, you will not get the flag, since the sequence is used to generate a key that is then used to decrypt the flag. Still, reversing this part of the game is not required, since you can run the game again with the corr

**Expected:** /* ----------------------------------- */
/* ------------ Constants ------------ */
/* ----------------------------------- */

const unsigned char encryptedFlagsToXor[8][48] = {
{0xed,0x82,0xd7,0xe9,0xd3,0xa2,0xc6,0x7c,0x1b,0x8e,0xd2,0xfa,0x26,0xd6,0x27,0x63,0x0a,0x51,0x9d,0x63,0xa4,0x19,0x20,0x3a,0xb9,0x78,0xab,0x6e,0xe3,0x81,0xda,0xcd,0xc4,0xa6,0x80,0x41,0x34,0xd3,0xd2,0xd6,0x33,0x93,0x36,0x6c,0x30,0x43,0xd0,0x11,0xe6,0x00,0x9a,0x14},
{0x52,0x6e,0xdd,0xf3,0x7a,0xf4,0x1f,0xd4,0xe5,0xa2,0xb4,0x0f,0x4b,0x66,0x0d,0x43,0xa0,0x10,0xe0,0x27,0xa4,0x19,0x20,0x3a,0x06,0x94,0xa1,0x74,0x5c,0x6d,0xd0,0xd7,0x6d,0xf0,0x59,0xe9,0xca,0xff,0xb4,0x23,0x5e,0x23,0x1c,0x4c,0x9a,0x02,0xad,0x55,0x59,0xec,0x90,0x0e},
{0xac,0x2e,0xa0,0x50,0xdd,0x34,0x5e,0x8a,0x1b,0xe2,0xc9,0xac,0x33,0xbb,0x96,0x24,0x84,0x9b,0x19,0x3d,0xfb,0xc3,0x7d,0x7b,0x06,0x94,0xa1,0x74,0xa2,0x2d,0xad,0x74,0xca,0x30,0x18,0xb7,0x34,0xbf,0xc9,0x80,0x26,0xfe,0x87,0x2b,0xbe,0x89,0x54,0x4f,0x59,0xec,0x90,0x0e},
{0x60,0x11,0xef,0x7a,0x0a,0xff,0x

## Source

- Repository: `TowerofHanoi/ToH-CTF-2025-Challenges`
- Path: `rev/rev-retro-mania/writeup/writeup.md`
- Commit: `c1e728b67ba618447b38bc69a53f81cfa64cd274`
- URL: https://github.com/TowerofHanoi/ToH-CTF-2025-Challenges/blob/c1e728b67ba618447b38bc69a53f81cfa64cd274/rev/rev-retro-mania/writeup/writeup.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
