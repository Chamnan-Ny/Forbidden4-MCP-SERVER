# Syncopated Beat (stego)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-E875D33C3C6D526B`
> Repository: JoanneBiltz/CTF-Writeups
> Original path: 2023_deadface_ctf/stego_syncopated_beat/README.md
> Source: https://github.com/JoanneBiltz/CTF-Writeups/blob/e31e2bc42087a4887929291f1e6dbcc2c3ed5b4c/2023_deadface_ctf/stego_syncopated_beat/README.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: steganography

**Category:** `steganography`
**Subcategory:** `audio_steganography`
**Platform:** 2023 Deadface CTF
**Difficulty:** 

## Description

We know there's a hidden message somewhere here, but none of our steg tools are able to reveal it. Maybe we need to think outside the box? It is a well-known fact that rock musicians are all Non-Incarnate Conscious Entities (NICEs) influenced. NICEs speak lyrics to them and insinuate their evil messages into the song. You are given two .wav files, Syncopated-Beat.wav and mysterious_music.wav.

## Concept

We know there's a hidden message somewhere here, but none of our steg tools are able to reveal it. Maybe we need to think outside the box? It is a well-known fact that rock musicians are all Non-Incarnate Conscious Entities (NICEs) influenced. NICEs speak lyrics to them and insinuate their evil messages into the song. You are given two .wav files, Syncopated-Beat.wav and mysterious_music.wav.

## Objective

Reproduce the documented solution for Syncopated Beat (stego) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Tools

file, audacity

## Phases

### exploitation: Solution

mysterious_music.wav has some distortion in the beginning of the song. I tried running it through QSSTV but didn't get anything usable. Listening to the audio file Syncopated-Beat.wav, halfway through a voice is heard but it sounds backwards. Open the file in Audacity and find the area where it is playing backwards and select it. Use effects/reverse to reverse the audio. Listen to the reversed audio and get a hint. It says to use the stego program used by Elliot in Mr Robot on the 2nd audio file

## Source

- Repository: `JoanneBiltz/CTF-Writeups`
- Path: `2023_deadface_ctf/stego_syncopated_beat/README.md`
- Commit: `e31e2bc42087a4887929291f1e6dbcc2c3ed5b4c`
- URL: https://github.com/JoanneBiltz/CTF-Writeups/blob/e31e2bc42087a4887929291f1e6dbcc2c3ed5b4c/2023_deadface_ctf/stego_syncopated_beat/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
