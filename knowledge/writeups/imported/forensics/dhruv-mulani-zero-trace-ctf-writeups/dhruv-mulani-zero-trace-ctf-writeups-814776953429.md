# Pauses Speak Louder — HackCTF Challenge Writeup

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-9616D284C60C0905`
> Repository: DHRUV-MULANI/zero-trace-ctf-writeups
> Original path: Pauses_Speak_Louder_Writeup.md
> Source: https://github.com/DHRUV-MULANI/zero-trace-ctf-writeups/blob/1d1ac62c4855690109197871d1eea9d5e4b35b71/Pauses_Speak_Louder_Writeup.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `network_forensics`
**Platform:** Unknown
**Difficulty:** 

## Description

Challenge: Pauses Speak Louder Category: Forensics / Network Steganography / Covert Channels Points: 200 Flag:

## Concept

Reproduce the documented solution for Pauses Speak Louder — HackCTF Challenge Writeup and recover the flag.

## Objective

Reproduce the documented solution for Pauses Speak Louder — HackCTF Challenge Writeup and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- 3. Extracting the Decryption Key from the Pauses
- 4. Reassembling and Decrypting the ICMP Packets
- 5. Bitmap Font Reconstruction

## Tools

python

## Phases

### exploitation: 3. Extracting the Decryption Key from the Pauses

Analyzing the inter-query arrival times ($\Delta t = t_{i+1} - t_i$) for {target_ip} queries to update.cdn-sync.net: Total queries = 129 $\rightarrow 128$ inter-packet gaps. Strictly bimodal distribution: Short intervals ($\approx 0.20\text{ s}$): Bit 0 Long intervals ($\approx 0.55\text{ s}$): Bit 1 The 128 decoded bits form a 16-byte key: Hex representation: 030d259e7be3efeca5178488cdb1bab5

**Expected:** 00000011 00001101 00100101 10011110 01111011 11100011 11101111 11101100
10100101 00010111 10000100 10001000 11001101 10110001 10111010 10110101

### exploitation: 4. Reassembling and Decrypting the ICMP Packets

The 52 ICMP packets from {target_ip} contain a 2-byte sequence header (0x0000 to 0x0033) followed by 900 bytes of data (last packet has 228 bytes), totaling 46,128 bytes: Bytes 0..16: Initialization Vector (IV) Bytes 16..46128: AES-128-CBC Ciphertext Decrypting with AES-128-CBC using the extracted pause key and decompressing with zlib yields 46,080 bytes of decompressed PCM audio (23,040 16-bit signed samples).

```python
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
import zlib

raw_payload = b"".join(chunks[i] for i in sorted(chunks.keys()))
iv = raw_payload[:16]
ct = raw_payload[16:]
key = bytes.fromhex("030d259e7be3efeca5178488cdb1bab5")

cipher = Cipher(algorithms.AES(key), modes.CBC(iv))
decryptor = cipher.decryptor()
pt = decryptor.update(ct) + decryptor.finalize()
decompressed = zlib.decompress(pt)  # 46,080 bytes
```

### recon: 5. Bitmap Font Reconstruction

Examining the LSB of the 23,040 samples reveals a binary raster image of dimensions $96 \times 240$ (or $192 \times 120$): Alternating rows are inverted (arr[r, c] ^ (r % 2)). Realigning the alternating rows unmasks a 14-pixel tall bitmap font reading:

## Source

- Repository: `DHRUV-MULANI/zero-trace-ctf-writeups`
- Path: `Pauses_Speak_Louder_Writeup.md`
- Commit: `1d1ac62c4855690109197871d1eea9d5e4b35b71`
- URL: https://github.com/DHRUV-MULANI/zero-trace-ctf-writeups/blob/1d1ac62c4855690109197871d1eea9d5e4b35b71/Pauses_Speak_Louder_Writeup.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
