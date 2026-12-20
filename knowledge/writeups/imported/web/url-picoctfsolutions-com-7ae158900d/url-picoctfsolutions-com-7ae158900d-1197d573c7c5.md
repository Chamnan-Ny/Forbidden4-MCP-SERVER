# Java Script Kiddie 2 picoCTF 2019 Solution

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-87F897CBA89F1EA3`
> Repository: url/picoctfsolutions-com-7ae158900d
> Original path: https://picoctfsolutions.com/picoctf-2019-java-script-kiddie-2
> Source: https://picoctfsolutions.com/picoctf-2019-java-script-kiddie-2
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** picoCTF
**Difficulty:** 

## Description

A harder key-based image challenge. The key setup is more complex than part 1.

## Concept

A harder key-based image challenge. The key setup is more complex than part 1.

## Objective

Reproduce the documented solution for Java Script Kiddie 2 picoCTF 2019 Solution and recover the flag.

## Prerequisites

- QR Code & Barcode DecoderDecode QR codes, Data Matrix, Aztec, PDF417, and 1D barcodes from any uploaded image. Browser-native, no upload to a server.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Tools

python, file, cyberchef, dig, pngcheck

## Phases

### exploitation: Solution

Want to try it yourself first? The guided walkthrough reveals hints one step at a time. 1. Step 1View and analyze the JavaScriptObservationThe challenge is client-side and talks about a key-based scheme, so all the scrambling logic is in the page source. Understanding how the key maps to column shifts comes before writing any solver.View page source on the challenge. The JavaScript has a more complex key combination scheme than part 1. Carefully read how each pair of key digits maps to a row-shi

**Expected:** reveals hints one step at a time.

## Source

- Repository: `url/picoctfsolutions-com-7ae158900d`
- Path: `https://picoctfsolutions.com/picoctf-2019-java-script-kiddie-2`
- Commit: ``
- URL: https://picoctfsolutions.com/picoctf-2019-java-script-kiddie-2

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
