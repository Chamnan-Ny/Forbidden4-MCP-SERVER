# LUTsOfFun

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-98CDC84FFA44778B`
> Repository: infobahnctf/CTF-2025
> Original path: rev/LUTsOfFun/README.md
> Source: https://github.com/infobahnctf/CTF-2025/blob/4fd49c2a87ef83fbb19d5eb674b149c99a43122d/rev/LUTsOfFun/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** CTF 2025
**Difficulty:** 

## Description

A friend gave me this Bitstream. He told me he hid a secret message and that it would be a LUT of fun to recover it!

## Concept

A friend gave me this Bitstream. He told me he hid a secret message and that it would be a LUT of fun to recover it!

## Objective

Reproduce the documented solution for LUTsOfFun and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- What's Inside the bitstream ?
- What's Inside the bitstream ? (command 2)
- How to solve then?

## Tools

file

## Phases

### analysis: What's Inside the bitstream ?

The bitstream is an AXI slave, which let us set the values of two registers: REG_KEY and REG_INDEX. We can also get a sample of the flag encrypted with this basic function: The flag is stored inside a ROM: And we can choose our word using the REG_INDEX.

Documented artifact:
// ROTL8(plaintext ^ key)
function automatic [BLOCK_SIZE-1:0] round (
    input logic [BLOCK_SIZE-1:0] s,
    input logic [KEY_SIZE-1:0] k
);
    logic [BLOCK_SIZE-1:0] tmp;
    tmp = s ^ k;
    return {tmp[BLOCK_SIZE-9:0], tmp[BLOCK_SIZE-1:BLOCK_SIZE-8]};
endfunction

### analysis: What's Inside the bitstream ? (command 2)

The bitstream is an AXI slave, which let us set the values of two registers: REG_KEY and REG_INDEX. We can also get a sample of the flag encrypted with this basic function: The flag is stored inside a ROM: And we can choose our word using the REG_INDEX.

Documented artifact:
localparam logic [31:0] FLAG_ROM [0:FLAG_LEN-1] = '{
    32'h696e666f, 32'h6261686e, 32'h7b623174, 32'h35747234, 32'h6d523376,
    32'h65727331, 32'h6e674361, 32'h6e423320, 32'h48347264, 32'h2c206255,
    32'h7420736f, 32'h6d657431, 32'h6d657320, 32'h796f7520, 32'h646f6e27,
    32'h74206e33, 32'h33642074, 32'h6f207265, 32'h76657273, 32'h65206576,
    32'h65727974, 32'h68696e67, 32'h203a307d
};

### exploitation: How to solve then?

Once you identifyed how to reset and how to get some ciphertext, you will get: knowing that the flag format is: infobahn{...} You will see that 0x6e666f69 is 4 bytes, and from that trying to recover "info" (0x696e666f) And you can see that just doing a simple bitshift of 8 you recover this part of the flag. Then you just have to increment REG_INDEX until you recovered the whole flag.

```py
ROTL8(plaintext[0] ^ 0) = ROTL8(0x696e666f ^ 0)
                        = ROTL8(0x696e666f)
                        = 0x6e666f69
```

## Source

- Repository: `infobahnctf/CTF-2025`
- Path: `rev/LUTsOfFun/README.md`
- Commit: `4fd49c2a87ef83fbb19d5eb674b149c99a43122d`
- URL: https://github.com/infobahnctf/CTF-2025/blob/4fd49c2a87ef83fbb19d5eb674b149c99a43122d/rev/LUTsOfFun/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
