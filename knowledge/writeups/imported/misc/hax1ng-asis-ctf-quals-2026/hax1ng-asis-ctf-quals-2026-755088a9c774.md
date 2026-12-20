# OutOfPhase

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-8744E349383A5A7A`
> Repository: hax1ng/ASIS-CTF-Quals-2026
> Original path: hardware/out-of-phase/README.md
> Source: https://github.com/hax1ng/ASIS-CTF-Quals-2026/blob/6fbef758995349449251592772d5605ed40b7da5/hardware/out-of-phase/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** ASIS CTF Quals 2026
**Difficulty:** 

## Description

Two useful files were provided: Running the binary gives away that it is the encoder, not a decoder: That is gold: instead of guessing the waveform format, we can reverse the exact encoder and generate our own known reference signals.

## Concept

Reproduce the documented solution for OutOfPhase and recover the flag.

## Objective

Reproduce the documented solution for OutOfPhase and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 3/3 snippets parsed; none executed.

## Indicators

- Exploitation
- Exploitation (command 2)
- Exploitation (command 3)

## Tools

python, ghidra

## Phases

### exploitation: Exploitation

Because every block before the payload is known once you know the callsign, carrier and noise count, you can generate a reference preamble and fit out the CFO: For each known preamble block, compare the captured FFT against the reference FFT; the phase difference grows almost linearly with time, and its slope is the frequency offset. Correct with a standard complex down-mix: After correction the QPSK points sharpen and the Reed–Solomon codewords validate with zero errors. Solve scripts: decode_d

```bash
./oopenc reference.wav EP2AES 1750 6 0 X
```

**Expected:** OPERATOR LOG 2026-08-20 1750Z DE EP2AES
...
PAYLOAD: <REDACTED_FLAG>

### exploitation: Exploitation (command 2)

Because every block before the payload is known once you know the callsign, carrier and noise count, you can generate a reference preamble and fit out the CFO: For each known preamble block, compare the captured FFT against the reference FFT; the phase difference grows almost linearly with time, and its slope is the frequency offset. Correct with a standard complex down-mix: After correction the QPSK points sharpen and the Reed–Solomon codewords validate with zero errors. Solve scripts: decode_d

```python
n = np.arange(start, start + 1280)
corrected = samples * np.exp(-1j * 2*np.pi * delta_f * n / 8000)
symbol = np.fft.fft(corrected)
```

**Expected:** OPERATOR LOG 2026-08-20 1750Z DE EP2AES
...
PAYLOAD: <REDACTED_FLAG>

### exploitation: Exploitation (command 3)

Because every block before the payload is known once you know the callsign, carrier and noise count, you can generate a reference preamble and fit out the CFO: For each known preamble block, compare the captured FFT against the reference FFT; the phase difference grows almost linearly with time, and its slope is the frequency offset. Correct with a standard complex down-mix: After correction the QPSK points sharpen and the Reed–Solomon codewords validate with zero errors. Solve scripts: decode_d

```python
from reedsolo import RSCodec
rs = RSCodec(64, nsize=255, fcr=5, prim=0x187, generator=2, c_exp=8)
```

**Expected:** OPERATOR LOG 2026-08-20 1750Z DE EP2AES
...
PAYLOAD: <REDACTED_FLAG>

## Lessons Learned

- A noise-looking magnitude spectrum does not mean there is no structure. Phase
- When you are given the encoder binary, generating known reference signals is
- Tiny frequency offsets matter enormously in tightly spaced OFDM — a 1–2 Hz CFO
- Protocol checks (the F frame marker, RS parity, OOPH magic, final CRC) each
- Do not mix radio parts from different callsigns — the decoy operator literally

## Source

- Repository: `hax1ng/ASIS-CTF-Quals-2026`
- Path: `hardware/out-of-phase/README.md`
- Commit: `6fbef758995349449251592772d5605ed40b7da5`
- URL: https://github.com/hax1ng/ASIS-CTF-Quals-2026/blob/6fbef758995349449251592772d5605ed40b7da5/hardware/out-of-phase/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
