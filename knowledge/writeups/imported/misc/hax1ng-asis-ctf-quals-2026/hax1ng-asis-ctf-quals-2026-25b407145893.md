# Silent Carrier

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-15D6177CDE895725`
> Repository: hax1ng/ASIS-CTF-Quals-2026
> Original path: hardware/silent-carrier/README.md
> Source: https://github.com/hax1ng/ASIS-CTF-Quals-2026/blob/6fbef758995349449251592772d5605ed40b7da5/hardware/silent-carrier/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** ASIS CTF Quals 2026
**Difficulty:** 

## Description

Two captures were provided: An IQ recording is a radio recording made *before* audio has been extracted — the two WAV channels are the I and Q components of a complex signal, so we can retune and demodulate in software. The WAV holds three DMR digital-radio transmissions. The USB traffic looks like an STM DFU firmware transfer, but its payload is actually a radio codeplug (the configuration database with channels, IDs, and privacy keys).

## Concept

Reproduce the documented solution for Silent Carrier and recover the flag.

## Objective

Reproduce the documented solution for Silent Carrier and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 6/6 snippets parsed; none executed.

## Indicators

- Initial Analysis
- Initial Analysis (command 2)
- Vulnerability / Core Concept
- Exploitation

## Tools

python, strings, tshark

## Phases

### analysis: Initial Analysis

Rebuilding the codeplug. The useful USB transfers carry 1032-byte fragments; concatenating them reconstructs the image: The result is exactly 851968 bytes (0xd0000), which dmrconfig recognizes as a TYT MD-UV380 codeplug (codeplug.txt). Radio ID 1234, contact ID 1 (group call), color code 1, time slot 1 — values that later appear in the RF transmission too, confirming the two captures belong together. The channels use TYT Enhanced Privacy. Eight 16-byte key records start at raw offset 0x59c0. Not

```bash
tshark -r Capture.pcapng -Y 'usb.data_len==1032' \
  -T fields -e usb.data_fragment \
  | tr -d '\n' | xxd -r -p > dfu.bin
```

**Expected:** The result is exactly 851968 bytes (0xd0000), which dmrconfig recognizes as a TYT MD-UV380 codeplug (codeplug.

### analysis: Initial Analysis (command 2)

Rebuilding the codeplug. The useful USB transfers carry 1032-byte fragments; concatenating them reconstructs the image: The result is exactly 851968 bytes (0xd0000), which dmrconfig recognizes as a TYT MD-UV380 codeplug (codeplug.txt). Radio ID 1234, contact ID 1 (group call), color code 1, time slot 1 — values that later appear in the RF transmission too, confirming the two captures belong together. The channels use TYT Enhanced Privacy. Eight 16-byte key records start at raw offset 0x59c0. Not

```python
z *= np.exp(-2j * np.pi * (-15500) * n / fs)
z = lfilter(firwin(1001, 8000, fs=fs), [1], z)[::50]
fm = np.angle(z[1:] * z[:-1].conj())
```

**Expected:** The result is exactly 851968 bytes (0xd0000), which dmrconfig recognizes as a TYT MD-UV380 codeplug (codeplug.

### analysis: Vulnerability / Core Concept

Two technical traps and one conceptual trap. Symbol-clock drift. At 48 kHz a DMR symbol is nominally 10 samples, but the real value was 10.00284 samples/symbol. That tiny error accumulates over a long transmission until you sample near symbol boundaries. Magnitude gating found exactly 594 bursts (256+142+196) spaced ~2880.818 samples apart; we fit a fractional* clock per PTT rather than rounding to 10. The 4 baseband levels [-3,-1,+1,+3] map to DMR dibits [3,2,0,1]. Each burst gives 132 payload

```python
fixed = bytes.fromhex("6e028d8acaeb9bbe4272fb82645631fa")
stream = AES.new(fixed, AES.MODE_ECB).encrypt(raw_radio_key)
mask49 = int.from_bytes(stream, "big") >> (128 - 49)
```

**Expected:** part 1:  86F46709D14E00 XOR 7856650BD34600 = FEA20202020800   (K7)
part 2/3: 10B72DB8489080 XOR EE152FBA4A9880 = FEA20202020800   (K8)

### exploitation: Exploitation

direct_best.py is the burst decoder: it gates the FM discriminator output into 594 bursts, fits the fractional symbol clock per group, slices 132 dibits/burst, deinterleaves + FEC-corrects each AMBE frame via libmbe, XORs the correct 49-bit privacy mask (K7 for part 1, K8 for parts 2/3), and writes .amb streams in the MD380-emulator format: The .amb streams are rendered to audio with an emulated MD380 firmware codec: The rendered audio (recovered_audio/best1.wav, best2.wav, best3.wav) is clean 1

```python
out.write(b".amb")
for frame in plaintext_frames:
    out.write(b"\0" + (frame >> 1).to_bytes(6, "big") + bytes([frame & 1]))
```

**Expected:** output into 594 bursts, fits the fractional symbol clock per group, slices 132 dibits/burst, deinterleaves + FEC-corrects each AMBE frame via libmbe, XORs the correct 49-bit privacy mask (K7 for part 1, K8 for parts 2/3), and writes .

### exploitation: Exploitation (command 2)

direct_best.py is the burst decoder: it gates the FM discriminator output into 594 bursts, fits the fractional symbol clock per group, slices 132 dibits/burst, deinterleaves + FEC-corrects each AMBE frame via libmbe, XORs the correct 49-bit privacy mask (K7 for part 1, K8 for parts 2/3), and writes .amb streams in the MD380-emulator format: The .amb streams are rendered to audio with an emulated MD380 firmware codec: The rendered audio (recovered_audio/best1.wav, best2.wav, best3.wav) is clean 1

```bash
md380-emu -d -i best1.amb -o best1.raw
ffmpeg -f s16le -ar 8000 -ac 1 -i best1.raw best1.wav
```

**Expected:** output into 594 bursts, fits the fractional symbol clock per group, slices 132 dibits/burst, deinterleaves + FEC-corrects each AMBE frame via libmbe, XORs the correct 49-bit privacy mask (K7 for part 1, K8 for parts 2/3), and writes .

### exploitation: Exploitation (command 3)

direct_best.py is the burst decoder: it gates the FM discriminator output into 594 bursts, fits the fractional symbol clock per group, slices 132 dibits/burst, deinterleaves + FEC-corrects each AMBE frame via libmbe, XORs the correct 49-bit privacy mask (K7 for part 1, K8 for parts 2/3), and writes .amb streams in the MD380-emulator format: The .amb streams are rendered to audio with an emulated MD380 firmware codec: The rendered audio (recovered_audio/best1.wav, best2.wav, best3.wav) is clean 1

```bash
cd recovered_audio && python3 decode_morse.py
part 1: ASISN0 K3Y
part 2: N0
part 3: V01C3
```

**Expected:** output into 594 bursts, fits the fractional symbol clock per group, slices 132 dibits/burst, deinterleaves + FEC-corrects each AMBE frame via libmbe, XORs the correct 49-bit privacy mask (K7 for part 1, K8 for parts 2/3), and writes .

## Lessons Learned

- Do not assume decoded radio audio must be speech — here it was deliberate CW,
- ASR is not evidence on bad vocoder audio; wrong keys produce confident,
- Tiny clock errors matter: 10 vs 10.00284 samples/symbol was the difference
- AMBE FEC error counts cannot choose the privacy key (FEC runs before the XOR).
- Byte order is a classic codeplug trap: the raw key bytes and the CPS display

## Source

- Repository: `hax1ng/ASIS-CTF-Quals-2026`
- Path: `hardware/silent-carrier/README.md`
- Commit: `6fbef758995349449251592772d5605ed40b7da5`
- URL: https://github.com/hax1ng/ASIS-CTF-Quals-2026/blob/6fbef758995349449251592772d5605ed40b7da5/hardware/silent-carrier/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
