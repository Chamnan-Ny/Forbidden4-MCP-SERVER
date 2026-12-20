# 300

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-379EEC42817E8253`
> Repository: hax1ng/Incognito-7.0-Writeups
> Original path: misc/300/writeup.md
> Source: https://github.com/hax1ng/Incognito-7.0-Writeups/blob/a5bcd4851cd6ec9cf7ba505d371c786f09d6c92c/misc/300/writeup.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** Unknown
**Difficulty:** 

## Description

A text file that looks completely empty is actually packed with data using spaces and tabs as binary. The file has two interleaved layers: "comment" lines starting with # encode a repeating XOR key ("norickrollbro..."), and the plain whitespace lines encode ciphertext. XOR them together and you get the flag.

## Concept

Reproduce the documented solution for 300 and recover the flag.

## Objective

Reproduce the documented solution for 300 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 4/4 snippets parsed; none executed.

## Indicators

- Initial Recon
- Building the Exploit
- Building the Exploit (command 2)
- Building the Exploit (command 3)

## Tools

python, file

## Phases

### recon: Initial Recon

The first thing to do with any mysterious file is run xxd on it to see the raw bytes: Three bytes stand out: 0x20 — space character 0x09 — tab character 0x0a — newline 0x23 — the # character, showing up at the start of every other line So blank.txt contains no visible text at all — just spaces, tabs, newlines, and the occasional #. It has exactly 18 lines. The pattern is rigid: odd-numbered lines are pure whitespace (32 characters each), even-numbered lines start with # and have 32 more whitespa

Documented artifact:
Line  1: len=32, no hash
Line  2: len=33, starts with '#'
Line  3: len=32, no hash
Line  4: len=33, starts with '#'
...

**Expected:** 00000000: 2020 0920 2009 0909 2020 0920 2009 0920    .  ...  .  .. 
00000010: 2020 0909 0920 0909 2020 0909 0909 2009    ... ..  .... .
00000020: 0a23 2009 0920 0909 0920 2009 0920 0909  .# .. ...  .. ..

### exploitation: Building the Exploit

Let's walk through the decoding step by step. Step 1: Decode the # lines (the key) For lines that start with #, skip the # itself, then read each remaining character: tab = 1, space = 0. Group bits into 8-bit chunks and convert to ASCII. This spits out: b'norickrollbronorickrollbronorickr' We've been rickrolled. The key is a repeating norickrollbro string — the challenge author hid a rickroll inside the XOR key, then hid that inside lines that look like code comments. Layers upon layers. Step 2:

```python
data = open('blank.txt', 'rb').read()
lines = data.split(b'\n')

key_bits = ''
for line in lines:
    if line.startswith(b'#'):
        payload = line[1:]  # skip the '#', keep everything else
        for b in payload:
            if b == 0x09:   # tab
                key_bits += '1'
            elif b == 0x20: # space
                key_bits += '0'

key_bytes = bytes(int(key_bits[i:i+8], 2) for i in range(0, len(key_bits), 8) if len(key_bits[i:i+8]) == 8)
print(key_bytes)
```

**Expected:** gives us the raw ciphertext: b"\x27\x26\x3b\x3d\x2f\x10\x19\x5e.

### exploitation: Building the Exploit (command 2)

Let's walk through the decoding step by step. Step 1: Decode the # lines (the key) For lines that start with #, skip the # itself, then read each remaining character: tab = 1, space = 0. Group bits into 8-bit chunks and convert to ASCII. This spits out: b'norickrollbronorickrollbronorickr' We've been rickrolled. The key is a repeating norickrollbro string — the challenge author hid a rickroll inside the XOR key, then hid that inside lines that look like code comments. Layers upon layers. Step 2:

```python
ct_bits = ''
for line in lines:
    if not line.startswith(b'#'):
        for b in line:
            if b == 0x09:
                ct_bits += '1'
            elif b == 0x20:
                ct_bits += '0'

ct_bytes = bytes(int(ct_bits[i:i+8], 2) for i in range(0, len(ct_bits), 8) if len(ct_bits[i:i+8]) == 8)
```

**Expected:** gives us the raw ciphertext: b"\x27\x26\x3b\x3d\x2f\x10\x19\x5e.

### exploitation: Building the Exploit (command 3)

Let's walk through the decoding step by step. Step 1: Decode the # lines (the key) For lines that start with #, skip the # itself, then read each remaining character: tab = 1, space = 0. Group bits into 8-bit chunks and convert to ASCII. This spits out: b'norickrollbronorickrollbronorickr' We've been rickrolled. The key is a repeating norickrollbro string — the challenge author hid a rickroll inside the XOR key, then hid that inside lines that look like code comments. Layers upon layers. Step 2:

```python
flag = bytes(a ^ b for a, b in zip(ct_bytes, (key_bytes * 10)))
print(flag)
```

**Expected:** gives us the raw ciphertext: b"\x27\x26\x3b\x3d\x2f\x10\x19\x5e.

### analysis: Running It

Putting it all together in one script: Output:

```python
data = open('blank.txt', 'rb').read()
lines = data.split(b'\n')

key_bits = ''
ct_bits = ''

for line in lines:
    if line.startswith(b'#'):
        payload = line[1:]
        for b in payload:
            if b == 0x09:   key_bits += '1'
            elif b == 0x20: key_bits += '0'
    else:
        for b in line:
            if b == 0x09:   ct_bits += '1'
            elif b == 0x20: ct_bits += '0'

key = bytes(int(key_bits[i:i+8], 2) for i in range(0, len(key_bits), 8) if len(key_bits[i:i+8]) == 8)
ct  = bytes(int(ct_bits[i:i+8],  2) for i in range(0, len(ct_bits),  8) if len(ct_bits[i:i+8])  == 8)

flag = bytes(a ^ b for a, b in zip(ct, key * 10))
print(flag.decode())
```

### analysis: Running It (command 2)

Putting it all together in one script: Output:

Documented artifact:
<REDACTED_FLAG>

## Lessons Learned

- Whitespace steganography hides data by encoding binary in characters that are visually identical (spaces and tabs). Any file with suspicious amounts of trailing or mixed whitespace is worth running through xxd.
- The challenge description is a hint. "Hidden in silence" was a direct pointer to whitespace. Always read flavor text — challenge authors put hints there.
- When you see alternating structure, there are probably two data streams. The # lines weren't decoration — they were a structural separator for the key track.
- Quick sanity check: if a file has consistent line lengths and weird tab/space distribution but no readable text, xxd it immediately. The byte values 0x09 and 0x20 will tell you everything.
- And yes, the key was a rickroll. Never gonna give you up.

## Source

- Repository: `hax1ng/Incognito-7.0-Writeups`
- Path: `misc/300/writeup.md`
- Commit: `a5bcd4851cd6ec9cf7ba505d371c786f09d6c92c`
- URL: https://github.com/hax1ng/Incognito-7.0-Writeups/blob/a5bcd4851cd6ec9cf7ba505d371c786f09d6c92c/misc/300/writeup.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
