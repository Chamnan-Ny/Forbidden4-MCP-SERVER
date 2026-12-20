# Basics

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-C9EDA0C5D70314B6`
> Repository: Dvd848/CTFs
> Original path: 2020_GoogleCTF/Basics.md
> Source: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2020_GoogleCTF/Basics.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** 2020 GoogleCTF
**Difficulty:** 

## Description

So this is basically a HW module representation in Verilog. The C++ part reads a password and feeds it to the HW module. The HW module reads one character at time into the data input, then stores it in a memory register, which is an array of 8 element, where each element is 7 bits wide (just enough for an ASCII character). This causes the magic and kittens wires to get a value based on the memory, and if the value is right - the open_safe wire is set, allowing us to read the flag. We can use a Verilog simulator to simulate the flow. We'll add a print for the expected value of kittens based on the constant in the code, and we'll use trial and error to populate the different memory registers u

## Concept

So this is basically a HW module representation in Verilog. The C++ part reads a password and feeds it to the HW module. The HW module reads one character at time into the data input, then stores it in a memory register, which is an array of 8 element, where each element is 7 bits wide (just enough for an ASCII character). This causes the magic and kittens wires to get a value based on the memory, and if the value is right - the open_safe wire is set, allowing us to read the flag. We can use a Verilog simulator to simulate the flow. We'll add a print for the expected value of kittens based on the constant in the code, and we'll use trial and error to populate the different memory registers u

## Objective

Reproduce the documented solution for Basics and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution
- Solution (command 2)
- Solution (command 3)

## Tools

netcat

## Phases

### exploitation: Solution

So this is basically a HW module representation in Verilog. The C++ part reads a password and feeds it to the HW module. The HW module reads one character at time into the data input, then stores it in a memory register, which is an array of 8 element, where each element is 7 bits wide (just enough for an ASCII character). This causes the magic and kittens wires to get a value based on the memory, and if the value is right - the open_safe wire is set, allowing us to read the flag. We can use a V

Documented artifact:
current   = 00000000000000000000000000000000000000000000000000000000
expected  = 00001010101011111110111101001011111000101101101111001100
open_safe = 0

**Expected:** module main;
    integer i;
    reg [6:0] memory [7:0]; // 8-element memory 7 bits wide
    reg [2:0] idx = 0; // 3 bit register
    
    wire [55:0] magic = {
        {memory[0], memory[5]},
        {memory[6], memory[2]},
        {memory[4], memory[3]},
        {memory[7], memory[1]}
    };
    
    wire [55:0] kittens = { magic[9:0],  magic[41:22], magic[21:10], magic[55:42] };
    assign open_safe = kittens == 56'd3008192072309708;
    
    initial 
        begin
            // We change these values via trial and error until "current" matches "expected"
            memory[0] = 7'b0;
            memory[1] = 7'b0;
            memory[2] = 7'b0;
            memory[3] = 7'b0;
            memory[4] = 7'b0;
            memory[5] = 7'b0;
            memory[6] = 7'b0;
            memory[7] = 7'b0;
            
            #1 $display("current   = %056b", kittens);
            #1 $display("expected  = %056b", 3008192072309708);
            #1 $display("open_safe = %0b", open_safe);
        
...
module main;
    integer i;
    reg [6:0] memory [7:0]; // 8-element memory 7 bits wide
    reg [2:0] idx = 0; // 3 bit register
    
    wire [55:0] magic = {
        {memory[0], memory[5]},

### exploitation: Solution (command 2)

So this is basically a HW module representation in Verilog. The C++ part reads a password and feeds it to the HW module. The HW module reads one character at time into the data input, then stores it in a memory register, which is an array of 8 element, where each element is 7 bits wide (just enough for an ASCII character). This causes the magic and kittens wires to get a value based on the memory, and if the value is right - the open_safe wire is set, allowing us to read the flag. We can use a V

Documented artifact:
memory[0] = 7'b0;

**Expected:** module main;
    integer i;
    reg [6:0] memory [7:0]; // 8-element memory 7 bits wide
    reg [2:0] idx = 0; // 3 bit register
    
    wire [55:0] magic = {
        {memory[0], memory[5]},
        {memory[6], memory[2]},
        {memory[4], memory[3]},
        {memory[7], memory[1]}
    };
    
    wire [55:0] kittens = { magic[9:0],  magic[41:22], magic[21:10], magic[55:42] };
    assign open_safe = kittens == 56'd3008192072309708;
    
    initial 
        begin
            // We change these values via trial and error until "current" matches "expected"
            memory[0] = 7'b0;
            memory[1] = 7'b0;
            memory[2] = 7'b0;
            memory[3] = 7'b0;
            memory[4] = 7'b0;
            memory[5] = 7'b0;
            memory[6] = 7'b0;
            memory[7] = 7'b0;
            
            #1 $display("current   = %056b", kittens);
            #1 $display("expected  = %056b", 3008192072309708);
            #1 $display("open_safe = %0b", open_safe);
        
...
module main;
    integer i;
    reg [6:0] memory [7:0]; // 8-element memory 7 bits wide
    reg [2:0] idx = 0; // 3 bit register
    
    wire [55:0] magic = {
        {memory[0], memory[5]},

### exploitation: Solution (command 3)

So this is basically a HW module representation in Verilog. The C++ part reads a password and feeds it to the HW module. The HW module reads one character at time into the data input, then stores it in a memory register, which is an array of 8 element, where each element is 7 bits wide (just enough for an ASCII character). This causes the magic and kittens wires to get a value based on the memory, and if the value is right - the open_safe wire is set, allowing us to read the flag. We can use a V

Documented artifact:
current   = 00000000000000000000000000000000000000000011111110000000
expected  = 00001010101011111110111101001011111000101101101111001100
open_safe = 0

**Expected:** module main;
    integer i;
    reg [6:0] memory [7:0]; // 8-element memory 7 bits wide
    reg [2:0] idx = 0; // 3 bit register
    
    wire [55:0] magic = {
        {memory[0], memory[5]},
        {memory[6], memory[2]},
        {memory[4], memory[3]},
        {memory[7], memory[1]}
    };
    
    wire [55:0] kittens = { magic[9:0],  magic[41:22], magic[21:10], magic[55:42] };
    assign open_safe = kittens == 56'd3008192072309708;
    
    initial 
        begin
            // We change these values via trial and error until "current" matches "expected"
            memory[0] = 7'b0;
            memory[1] = 7'b0;
            memory[2] = 7'b0;
            memory[3] = 7'b0;
            memory[4] = 7'b0;
            memory[5] = 7'b0;
            memory[6] = 7'b0;
            memory[7] = 7'b0;
            
            #1 $display("current   = %056b", kittens);
            #1 $display("expected  = %056b", 3008192072309708);
            #1 $display("open_safe = %0b", open_safe);
        
...
module main;
    integer i;
    reg [6:0] memory [7:0]; // 8-element memory 7 bits wide
    reg [2:0] idx = 0; // 3 bit register
    
    wire [55:0] magic = {
        {memory[0], memory[5]},

## Source

- Repository: `Dvd848/CTFs`
- Path: `2020_GoogleCTF/Basics.md`
- Commit: `eaad41f2cb9679fd9be8ce6ab36018ec48008228`
- URL: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2020_GoogleCTF/Basics.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
