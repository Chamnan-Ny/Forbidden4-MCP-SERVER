# Pico Bank picoMini by CMU-Africa Solution

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-51BEC625DCFEA7B0`
> Repository: url/picoctfsolutions-com-ef106f099a
> Original path: https://picoctfsolutions.com/picomini-by-cmu-africa-pico-bank
> Source: https://picoctfsolutions.com/picomini-by-cmu-africa-pico-bank
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** Picoctfsolutions Com Ef 106 F 099 A
**Difficulty:** 

## Description

A banking APK hides credentials in its source code and encodes transaction amounts as binary strings. Decompile the app, find the OTP hardcoded in strings.xml and decode the binary amounts to recover the flag, then confirm by sending the OTP to the server. Setup Download the APK file. Install jadx: sudo apt install jadx

## Concept

A banking APK hides credentials in its source code and encodes transaction amounts as binary strings. Decompile the app, find the OTP hardcoded in strings.xml and decode the binary amounts to recover the flag, then confirm by sending the OTP to the server. Setup Download the APK file. Install jadx: sudo apt install jadx

## Objective

Reproduce the documented solution for Pico Bank picoMini by CMU-Africa Solution and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Tools

curl, python, gdb, strings, file, ghidra, jadx, frida

## Phases

### exploitation: Solution

Want to try it yourself first? The guided walkthrough reveals hints one step at a time. 1. Step 1Decompile with jadx for readable JavaObservationThe challenge provides an APK, which packages Android DEX bytecode rather than readable source. A decompiler like jadx turns that DEX back into Java, which has to happen before any static analysis.jadx converts Android DEX bytecode to near-readable Java source. This is easier to analyze than raw smali.bashjadx -d pico_bank_src/ picobank.apkWhat didn't w

**Expected:** reveals hints one step at a time.

## Source

- Repository: `url/picoctfsolutions-com-ef106f099a`
- Path: `https://picoctfsolutions.com/picomini-by-cmu-africa-pico-bank`
- Commit: ``
- URL: https://picoctfsolutions.com/picomini-by-cmu-africa-pico-bank

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
