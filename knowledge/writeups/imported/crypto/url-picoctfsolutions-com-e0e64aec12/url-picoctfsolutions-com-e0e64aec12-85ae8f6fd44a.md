# morse-code picoCTF 2022 Solution

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-97A3EA4910C46B9F`
> Repository: url/picoctfsolutions-com-e0e64aec12
> Original path: https://picoctfsolutions.com/picoctf-2022-morse-code
> Source: https://picoctfsolutions.com/picoctf-2022-morse-code
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `classical_ciphers`
**Platform:** picoCTF
**Difficulty:** 

## Description

A short WAV file encodes the flag in Morse. Decode the audio, replace spaces with underscores, and wrap it in picoCTF{...}. Setup Download morse_chal.wav Download morse_chal.wav and have a Morse audio decoder ready (e.g., morsecode.world → Audio Decoder, or our Morse Decoder tool for dot-dash text).

## Concept

A short WAV file encodes the flag in Morse. Decode the audio, replace spaces with underscores, and wrap it in picoCTF{...}. Setup Download morse_chal.wav Download morse_chal.wav and have a Morse audio decoder ready (e.g., morsecode.world → Audio Decoder, or our Morse Decoder tool for dot-dash text).

## Objective

Reproduce the documented solution for morse-code picoCTF 2022 Solution and recover the flag.

## Prerequisites

- Morse Code DecoderDecode Morse code to plain text or encode text to Morse code. Supports all letters, digits, and common punctuation. Cipher Identifier & Auto-DecoderPaste any ciphertext and the tool auto-runs every common decoder (base64, hex, Morse, ROT, Atbash, Bacon, binary, decimal, URL) and ranks the results by English-likeness.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Tools

python, file

## Phases

### exploitation: Solution

Want to try it yourself first? The guided walkthrough reveals hints one step at a time. 1. Step 1Run the audio through a decoderObservationThe challenge gives a WAV file and the description says Morse code outright. Feed the audio into an online Morse audio decoder and read the letters out.The file is only ~30 seconds long; most online Morse decoders output the letters immediately.What didn't work firstTried: Trying to listen to the audio and manually transcribe dots and dashes by ear.Manually t

**Expected:** reveals hints one step at a time.

## Source

- Repository: `url/picoctfsolutions-com-e0e64aec12`
- Path: `https://picoctfsolutions.com/picoctf-2022-morse-code`
- Commit: ``
- URL: https://picoctfsolutions.com/picoctf-2022-morse-code

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
