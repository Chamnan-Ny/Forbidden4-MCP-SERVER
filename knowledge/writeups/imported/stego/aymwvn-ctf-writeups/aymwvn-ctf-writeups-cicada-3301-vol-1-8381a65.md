# Cicada-3301 Vol:1

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-E75EB8325CD9D940`
> Repository: Aymwvn/CTF-Writeups
> Original path: steganography/thm_cicada-3301-vol1/README.md
> Source: https://github.com/Aymwvn/CTF-Writeups/blob/ab5c7caad986ebdfcc99c1677aea89f82f12d053/steganography/thm_cicada-3301-vol1/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: steganography

**Category:** `steganography`
**Subcategory:** `audio_steganography`
**Platform:** TryHackMe
**Difficulty:** medium

## Description

Premise: this room is a recreation of the real Cicada 3301 puzzles — a series of famously elaborate, real-world internet puzzle hunts that ran from 2012 onward, allegedly used as a recruitment filter for a mysterious organization. There's no machine to hack here — the entire room is a layered puzzle chain: each solved step doesn't give you a flag, it gives you the *next* clue, often on an entirely different website or platform. That structure is the whole point of the room, and it's reflected in how this writeup is organized — one section per task, each one only solvable because of what came before it.

## Concept

Reproduce the documented solution for Cicada-3301 Vol:1 and recover the flag.

## Objective

Reproduce the documented solution for Cicada-3301 Vol:1 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 4/4 snippets parsed; none executed.

## Indicators

- Audio Steganography (Spectrogram Analysis) · QR Code Decoding · Base64 Decoding (Multi-Layer) · Vigenère Cipher Cryptanalysis · Image Steganography (steghide) · Image Steganography

## Tools

file, steghide, cyberchef, dcode, sonic-visualiser

## Phases

### analysis: Task 1 — Download!

Room text: "Hello, we are looking for highly intelligent individuals. To find them, we have devised a test. There is a message hidden in this image. Download and unzip the folder given to begin. Good Luck. -3301"* Question: *Download and unzip the given folder* — No answer needed. Commands: Output: Why this step: Nothing to solve yet — just setting up the workspace. The unzip reveals the two files that drive the entire rest of the room: 3301.wav (an audio file — Task 2) and welcome.jpg (an image

```bash
ls
unzip Cicada_3301_1586991734089.zip
```

**Expected:** 3301.wav  Cicada_3301_1586991734089.zip  welcome.jpg

### analysis: Task 4 — Gather Metadata

Room text: "Good Luck. -3301. Use Steganography tools to gather metadata from Welcome.jpg as well as find the hidden message inside of the image file."* Questions: Using the found passphrase along with Stego tools, find the secret message* — No answer needed What link is given?* → https://imgur.com/a/c0ZSZga Command: Output: Why this step: This is the payoff for the entire Task 3 puzzle chain — steghide needed the *exact* correct passphrase to extract anything at all, and everything up to this p

```bash
steghide extract -sf welcome.jpg
# Enter passphrase: Ju5T_4_P455phr453!
cat invitation.txt
```

### analysis: Task 4 — Gather Metadata (command 2)

Room text: "Good Luck. -3301. Use Steganography tools to gather metadata from Welcome.jpg as well as find the hidden message inside of the image file."* Questions: Using the found passphrase along with Stego tools, find the secret message* — No answer needed What link is given?* → https://imgur.com/a/c0ZSZga Command: Output: Why this step: This is the payoff for the entire Task 3 puzzle chain — steghide needed the *exact* correct passphrase to extract anything at all, and everything up to this p

Documented artifact:
Enter passphrase:
wrote extracted data to "invitation.txt".

https://imgur.com/a/c0ZSZga

### analysis: Task 5 — Find Hidden Files

Room text: "I am surprised you have made it this far... I doubt you will make it any further. -3301. Use Stego tools to find the hidden files inside of the image."* Questions: Using stego tools, find the hidden file inside of the image* — No answer needed What tool did you use to find the hidden file?* → outguess Hint provided by the room: "Use the same tool used to extract data in the original Cicada challenges"* Command: Why outguess and not steghide again: After grabbing the new image linked

```bash
./outguess -r /root/Desktop/cicada/writeup/8S80aQw.jpg /root/Desktop/cicada/writeup/output.txt
```

### exfiltration: 6.1 Reading the extracted PGP-signed message

Command: Output: Why this matters (tying back to the Concept Glossary): the PGP wrapper is a signature, not encryption — the instructions were readable immediately. The actual puzzle here is two-fold: (1) figure out *which document* this hash refers to, and (2) once found, apply the I:line:char coordinate list against it.

```bash
cat output.txt
```

**Expected:** Output: Why this matters (tying back to the Concept Glossary): the PGP wrapper is a signature, not encryption — the instructions were readable immediately.

### exfiltration: 6.1 Reading the extracted PGP-signed message (command 2)

Command: Output: Why this matters (tying back to the Concept Glossary): the PGP wrapper is a signature, not encryption — the instructions were readable immediately. The actual puzzle here is two-fold: (1) figure out *which document* this hash refers to, and (2) once found, apply the I:line:char coordinate list against it.

Documented artifact:
-----BEGIN PGP SIGNED MESSAGE-----
Hash: SHA1

Welcome again.

Here is a book code.  To find the book, break this hash:

b6a233fb9b2d8772b636ab581169b58c98bd4b8df25e4529...82d5b6002a16bc20c1560828348

Use positive integers to go forward in the text use negative integers to go backwards in the text.

I:1:6
I:2:15
I:3:26
I:5:4
I:6:15
I:10:26
/
/
I:13:5
I:13:1
I:14:7
I:3:29
I:19:8
I:22:25
/
I:23:-1
I:19:-1
I:2:21
I:5:9
I:24:-2
I:22:1
I:38:1

Good luck.

3301

-----BEGIN PGP SIGNATURE-----

**Expected:** Output: Why this matters (tying back to the Concept Glossary): the PGP wrapper is a signature, not encryption — the instructions were readable immediately.

## Lessons Learned

- Steganography is a toolbox problem, not a one-tool problem.
- This single room required three genuinely different hiding techniques — spectrogram-encoded audio, steghide's bit-level embedding, and outguess's JPEG-DCT-based embedding — and none of them are interchangeable.
- Real stego-analysis work means being willing to try multiple tools and recognize when one *isn't* the right fit, rather than assuming a wrong passphrase when actually the tool itself is wrong.
- Encoding is not encryption, and recognizing the difference matters.
- Base64 layers here were pure obfuscation with zero real security — reversible by anyone with any decoder, no key required.
- The Vigenère cipher, by contrast, genuinely required the correct key to reverse.

## Source

- Repository: `Aymwvn/CTF-Writeups`
- Path: `steganography/thm_cicada-3301-vol1/README.md`
- Commit: `ab5c7caad986ebdfcc99c1677aea89f82f12d053`
- URL: https://github.com/Aymwvn/CTF-Writeups/blob/ab5c7caad986ebdfcc99c1677aea89f82f12d053/steganography/thm_cicada-3301-vol1/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
