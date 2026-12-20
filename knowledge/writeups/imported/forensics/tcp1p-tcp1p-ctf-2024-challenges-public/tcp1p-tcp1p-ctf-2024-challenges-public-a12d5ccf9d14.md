# Skibidi Image Format Specification

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-288D45B0EC0B88A1`
> Repository: TCP1P/TCP1P-CTF-2024-Challenges-Public
> Original path: Forensics/Skibidi Format/dist/spec.html
> Source: https://github.com/TCP1P/TCP1P-CTF-2024-Challenges-Public/blob/2b2beba308ac57f743ee80593c86ce071245c406/Forensics/Skibidi%20Format/dist/spec.html
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** TCP 1 P CTF 2024 Challenges Public
**Difficulty:** 

## Description

A Skibidi file is composed of two main sections: 1. Header: Contains metadata about the image, compression, and encryption details. 2. Data Section: Holds the encrypted and compressed pixel data. Total Header Size: 58 bytes

## Concept

A Skibidi file is composed of two main sections: 1. Header: Contains metadata about the image, compression, and encryption details. 2. Data Section: Holds the encrypted and compressed pixel data. Total Header Size: 58 bytes

## Objective

Reproduce the documented solution for Skibidi Image Format Specification and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- File Structure Overview
- Magic Number

## Tools

file

## Phases

### analysis: File Structure Overview

A Skibidi file is composed of two main sections: 1. Header: Contains metadata about the image, compression, and encryption details. 2. Data Section: Holds the encrypted and compressed pixel data. Total Header Size: 58 bytes

**Expected:** +----------------------+-----------------------+
    |       Header         |      Data Section     |
    +----------------------+-----------------------+
    |  Magic Number (4B)   | Encrypted Data        |
    |  Width (4B)          |                       |
    |  Height (4B)         |                       |
    |  Channels (1B)       |                       |
    |  Compression ID (1B) |                       |
    |  AES Key (32B)       |                       |
    |  AES IV (12B)        |                       |
    +----------------------+-----------------------+

### analysis: Magic Number

Offset: 0 bytes Size: 4 bytes Description: A unique identifier to recognize the Skibidi file format. Value: ASCII string "SKB1"

**Expected:** Bytes 0-3: 'S' 'K' 'B' '1'

## Source

- Repository: `TCP1P/TCP1P-CTF-2024-Challenges-Public`
- Path: `Forensics/Skibidi Format/dist/spec.html`
- Commit: `2b2beba308ac57f743ee80593c86ce071245c406`
- URL: https://github.com/TCP1P/TCP1P-CTF-2024-Challenges-Public/blob/2b2beba308ac57f743ee80593c86ce071245c406/Forensics/Skibidi%20Format/dist/spec.html

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
