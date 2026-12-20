# Problem statement

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-505B5BA4F41644A3`
> Repository: pwn2winctf/challenges-2020
> Original path: rev-pwn-hw-Hardware-Trojan/README.md
> Source: https://github.com/pwn2winctf/challenges-2020/blob/7cd1fc3a31f9a91bbb84d4b96b442b2966ee2b3c/rev-pwn-hw-Hardware-Trojan/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** Challenges 2020
**Difficulty:** 

## Description

rocket-chip.diff: to be applied over the rocket-chip repository.

## Concept

rocket-chip.diff: to be applied over the rocket-chip repository.

## Objective

Reproduce the documented solution for Problem statement and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- LUTs
- LUTs (command 2)
- Constructing a bigger comparator
- WTF is `_GEN_277`?

## Tools

objdump, strings, file, ida

## Phases

### analysis: LUTs

LUT is just an abbreviation for *look-up table*. It is just a table on which you can look for the inputs' value and see which output is associated with them. If you studied digital logic, you might have called this a truth table. If you have 6 inputs, you can represent this table as a 26 == 64-bit value. Each bit of the value represents the output for a given set of inputs. We wrote a small tool that receives the value of the .INIT parameter and the desired output (0 or 1), then lists every set

```bash
./lut.py 0x9009000000009009 1
000000
000011
001100
001111
110000
110011
111100
111111
```

**Expected:** output is associated with them.

### analysis: LUTs (command 2)

LUT is just an abbreviation for *look-up table*. It is just a table on which you can look for the inputs' value and see which output is associated with them. If you studied digital logic, you might have called this a truth table. If you have 6 inputs, you can represent this table as a 26 == 64-bit value. Each bit of the value represents the output for a given set of inputs. We wrote a small tool that receives the value of the .INIT parameter and the desired output (0 or 1), then lists every set

Documented artifact:
LUT6 #(
    .INIT(64'h9009000000009009)) 
    \trig_pc[63]_i_11 
       (.I0(\a_data_reg[63] [59]),
        .I1(_GEN_277[122]),
        .I2(\a_data_reg[63] [58]),
        .I3(_GEN_277[121]),
        .I4(_GEN_277[120]),
        .I5(\a_data_reg[63] [57]),
        .O(\trig_jalr_count_reg[0]_5 [3]));

**Expected:** output is associated with them.

### analysis: Constructing a bigger comparator

To compare more than 4 bits, we would just need to combine the \trig_jalr_count_reg[0]_5 [i] (for each i) nets together. These nets are actually outputs of the Rocket module, connected here to {core_n_1485,core_n_1486,core_n_1487,core_n_1488}, which are combined together using a CARRY4 cell here. Of course, you can try to understand what a CARRY4 does by looking at the Verilog description of cells provided by the yosys project. However, it is much easier to understand them by reading the Xilinx

Documented artifact:
CARRY4 \trig_pc_reg[63]_i_8 
       (.CI(\trig_pc_reg[63]_i_10_n_0 ),
        .CO({\trig_pc_reg[63]_i_8_n_0 ,\trig_pc_reg[63]_i_8_n_1 ,\trig_pc_reg[63]_i_8_n_2 ,\trig_pc_reg[63]_i_8_n_3 }),
        .CYINIT(\ ),
        .DI({\ ,\ ,\ ,\ }),
        .S({core_n_1485,core_n_1486,core_n_1487,core_n_1488}));

**Expected:** outputs of the Rocket module, connected here to {core_n_1485,core_n_1486,core_n_1487,core_n_1488}, which are combined together using a CARRY4 cell here.

### analysis: WTF is `_GEN_277`?

You probably already know the answer – it's the trigger string (*i.e.*, the flag for Part 1). But how is it computed? At this point, we could say we don't care and just simulate the circuit until some string starting with CTF-BR{ pops up at _GEN_277. However, since we are ever curious, we look for the flip-flops driving these signals. These flip-flops are very interesting because each one has its output Q connected to the input D of the previous one. Hey, this looks like a *shift register*, shif

```bash
./lut.py 6 1
01
10
```

**Expected:** output Q connected to the input D of the previous one.

### analysis: WTF is `_GEN_277`? (command 2)

You probably already know the answer – it's the trigger string (*i.e.*, the flag for Part 1). But how is it computed? At this point, we could say we don't care and just simulate the circuit until some string starting with CTF-BR{ pops up at _GEN_277. However, since we are ever curious, we look for the flip-flops driving these signals. These flip-flops are very interesting because each one has its output Q connected to the input D of the previous one. Hey, this looks like a *shift register*, shif

```bash
./lfsr.py
tap at 120: \trig_mem_data[120]_i_1_n_0
tap at 125: \trig_mem_data[125]_i_1_n_0
tap at 126: \trig_mem_data[126]_i_1_n_0
tap at 127: \trig_mem_data_reg_n_0_[0]
initial value: 0x5adf01e748ef22e547ce8210c60e48ff
polynomial: 0xe1000000000000000000000000000000
flag: CTF-<REDACTED_FLAG>
```

**Expected:** output Q connected to the input D of the previous one.

## Source

- Repository: `pwn2winctf/challenges-2020`
- Path: `rev-pwn-hw-Hardware-Trojan/README.md`
- Commit: `7cd1fc3a31f9a91bbb84d4b96b442b2966ee2b3c`
- URL: https://github.com/pwn2winctf/challenges-2020/blob/7cd1fc3a31f9a91bbb84d4b96b442b2966ee2b3c/rev-pwn-hw-Hardware-Trojan/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
