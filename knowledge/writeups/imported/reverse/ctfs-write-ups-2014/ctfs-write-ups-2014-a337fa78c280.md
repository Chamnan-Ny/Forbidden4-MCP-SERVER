# SECCON CTF 2014: The Golden Gate

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-6826C2761702A996`
> Repository: ctfs/write-ups-2014
> Original path: seccon-ctf-2014/the-golden-gate/README.md
> Source: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/seccon-ctf-2014/the-golden-gate/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `binary_patching`
**Platform:** Seccon CTF 2014
**Difficulty:** 

## Description

This challenge is fairly straightforward: you are given some pictures of an encoder board and a ciphertext. To solve this challenge, you need to understand the encoder board and reverse-engineer it to decrypt the ciphertext. But understanding the encoder board was a bit tricky due to many wires crossing each other and some sneaky use of pull-up and pull-down inputs. First things first, we need to know what the chips are on the board, but luckily we can clearly see the name and a quick Google search for a datasheet gives us the information we need. The chip they used is a “quad 2-input nand gate”. This means that in each chip there are four NAND gates and each NAND gate has two inputs and one

## Concept

This challenge is fairly straightforward: you are given some pictures of an encoder board and a ciphertext. To solve this challenge, you need to understand the encoder board and reverse-engineer it to decrypt the ciphertext. But understanding the encoder board was a bit tricky due to many wires crossing each other and some sneaky use of pull-up and pull-down inputs. First things first, we need to know what the chips are on the board, but luckily we can clearly see the name and a quick Google search for a datasheet gives us the information we need. The chip they used is a “quad 2-input nand gate”. This means that in each chip there are four NAND gates and each NAND gate has two inputs and one

## Objective

Reproduce the documented solution for SECCON CTF 2014: The Golden Gate and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up
- Write-up (command 2)

## Tools

file

## Phases

### analysis: Write-up

This challenge is fairly straightforward: you are given some pictures of an encoder board and a ciphertext. To solve this challenge, you need to understand the encoder board and reverse-engineer it to decrypt the ciphertext. But understanding the encoder board was a bit tricky due to many wires crossing each other and some sneaky use of pull-up and pull-down inputs. First things first, we need to know what the chips are on the board, but luckily we can clearly see the name and a quick Google sea

Documented artifact:
led1 = XOR(button1, button6, button8)
led2 = !button2 (This is the simplification of XOR(!button3, button3, button2))
led3 = !button3 (XOR'ing with 1 is the same as a NOT)
led4 = XOR(button2, button3, button6, button8)
led5 = XOR(button2, button7)
led6 = XOR(button2, button4, button6)
led7 = XOR(button2, button4)
led8 = XOR(button2, button3, button5)

**Expected:** gives us the information we need.

### analysis: Write-up (command 2)

This challenge is fairly straightforward: you are given some pictures of an encoder board and a ciphertext. To solve this challenge, you need to understand the encoder board and reverse-engineer it to decrypt the ciphertext. But understanding the encoder board was a bit tricky due to many wires crossing each other and some sneaky use of pull-up and pull-down inputs. First things first, we need to know what the chips are on the board, but luckily we can clearly see the name and a quick Google sea

Documented artifact:
button3 = !led3
button2 = !led2
button4 = XOR(button2, led7)
button7 = XOR(button2, led5)
button5 = XOR(button2, button3, led8)
button6 = XOR(button2, button4, led6)
button8 = XOR(button2, button3, button6, led4)
button1 = XOR(button6, button8, led1)

**Expected:** gives us the information we need.

## Source

- Repository: `ctfs/write-ups-2014`
- Path: `seccon-ctf-2014/the-golden-gate/README.md`
- Commit: `b02bcbb2737907dd0aa39c5d4df1d1e270958f54`
- URL: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/seccon-ctf-2014/the-golden-gate/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
