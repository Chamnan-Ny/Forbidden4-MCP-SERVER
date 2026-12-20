# Interacting with the Server

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-284643E91CD0CE3A`
> Repository: sajjadium/ctf-archives
> Original path: ctfs/Securinets/2026/Quals/crypto/Old_Calculator/ReadMe.md
> Source: https://github.com/sajjadium/ctf-archives/blob/39d1e8aae2d41a7424265874ec97f6c64f8f20f1/ctfs/Securinets/2026/Quals/crypto/Old_Calculator/ReadMe.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** Ctfs
**Difficulty:** 

## Description

Cryptography pts We had a 4-bit calculator capable of performing simple operations and storing their results. My little brother kept repeating the same operation until its tiny memory was full. Luckily, I managed to upgrade it to 8 bits, giving it 200 bytes of memory: 100 bytes for inputs and 100 bytes for results. There's just one catch: the calculator erases its entire history as soon as I display the results. Can you figure out what he was doing before it's too late?

## Concept

Cryptography pts We had a 4-bit calculator capable of performing simple operations and storing their results. My little brother kept repeating the same operation until its tiny memory was full. Luckily, I managed to upgrade it to 8 bits, giving it 200 bytes of memory: 100 bytes for inputs and 100 bytes for results. There's just one catch: the calculator erases its entire history as soon as I display the results. Can you figure out what he was doing before it's too late?

## Objective

Reproduce the documented solution for Interacting with the Server and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

**Expected:** // Add x[2]=x[0]*x[1]
{"operation":"add","source":["x","x"],"source_index1":0,"source_index2":1,"destination":"x","dest_index":2}

// Multiply y[2]=x[0]*y[1]
{"operation":"mult","source":["x","y"],"source_index1":0,"source_index2":1,"destination":"y","dest_index":2} 

// Add constant y[2]=x[0]+10
{"operation":"add_const","source":"x","index":0,"const":10,"destination":"y","dest_index":1}

// Multiply constant x[5]=y[1]+5
{"operation":"mult_const","source":"y","index":1,"const":5,"destination":"x","dest_index":5}

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

Documented artifact:
# Submit to get the value of x (input) or y (output) in the chosen index
'{"operation": "submit", "source": "x", "index": 0}'

## Source

- Repository: `sajjadium/ctf-archives`
- Path: `ctfs/Securinets/2026/Quals/crypto/Old_Calculator/ReadMe.md`
- Commit: `39d1e8aae2d41a7424265874ec97f6c64f8f20f1`
- URL: https://github.com/sajjadium/ctf-archives/blob/39d1e8aae2d41a7424265874ec97f6c64f8f20f1/ctfs/Securinets/2026/Quals/crypto/Old_Calculator/ReadMe.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
