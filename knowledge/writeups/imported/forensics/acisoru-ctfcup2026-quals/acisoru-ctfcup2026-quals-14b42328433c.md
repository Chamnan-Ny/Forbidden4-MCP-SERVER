# Maintenance window: recovering a flag from chirp telemetry

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-A660079842A10959`
> Repository: acisoru/ctfcup2026-quals
> Original path: forensics/chik-chirik/solve/WRITEUP.md
> Source: https://github.com/acisoru/ctfcup2026-quals/blob/a2b908b6fc9bcf44bf3aa8bad19b1932a167929c/forensics/chik-chirik/solve/WRITEUP.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** Ctfcup 2026 Quals
**Difficulty:** 

## Description

The transmitter makes three decisions for each logical frame bit. Two bits from a linear generator become a selector, while a third generator bit masks the plaintext through a differential phase equation. These three bits form a small symbol. Error correction expands groups of three symbols into groups of seven. Finally, each encoded symbol chooses a chirp waveform and its sign. We reverse those transformations in the opposite order: 1. Read the WAV and divide it into fixed-size physical symbols. 2. Identify a chirp and polarity for each physical symbol. 3. Decode each seven-symbol Reed–Solomon block. 4. Extract the two exposed generator bits per logical symbol. 5. Recover the generator's in

## Concept

The transmitter makes three decisions for each logical frame bit. Two bits from a linear generator become a selector, while a third generator bit masks the plaintext through a differential phase equation. These three bits form a small symbol. Error correction expands groups of three symbols into groups of seven. Finally, each encoded symbol chooses a chirp waveform and its sign. We reverse those transformations in the opposite order: 1. Read the WAV and divide it into fixed-size physical symbols. 2. Identify a chirp and polarity for each physical symbol. 3. Decode each seven-symbol Reed–Solomon block. 4. Extract the two exposed generator bits per logical symbol. 5. Recover the generator's in

## Objective

Reproduce the documented solution for Maintenance window: recovering a flag from chirp telemetry and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 2. Reproduce the demonstration
- 2. Reproduce the demonstration (command 2)
- 2. Reproduce the demonstration (command 3)
- 4. Read the recording without losing framing

## Tools

python, file

## Phases

### analysis: 2. Reproduce the demonstration

From this directory: All three commands recover the same example flag. To save the exact payload bytes and a diagnostic report: Diagnostics go to stderr. The recovered UTF-8 payload goes to stdout; binary payloads are printed using a byte representation. -o always saves the exact raw payload bytes. The JSON report includes state words, rank, correction counts, padding, and the verified checksum. Keep input and output paths distinct. For another challenge capture: The current transmitter takes a

```bash
python3 solve.py examples/demo.wav
python3 solve.py examples/demo-corrupted.wav
python3 solve.py examples/demo-noisy.wav
```

**Expected:** output paths distinct.

### analysis: 2. Reproduce the demonstration (command 2)

From this directory: All three commands recover the same example flag. To save the exact payload bytes and a diagnostic report: Diagnostics go to stderr. The recovered UTF-8 payload goes to stdout; binary payloads are printed using a byte representation. -o always saves the exact raw payload bytes. The JSON report includes state words, rank, correction counts, padding, and the verified checksum. Keep input and output paths distinct. For another challenge capture: The current transmitter takes a

```bash
python3 solve.py examples/demo.wav -o recovered.bin --report report.json
```

**Expected:** output paths distinct.

### analysis: 2. Reproduce the demonstration (command 3)

From this directory: All three commands recover the same example flag. To save the exact payload bytes and a diagnostic report: Diagnostics go to stderr. The recovered UTF-8 payload goes to stdout; binary payloads are printed using a byte representation. -o always saves the exact raw payload bytes. The JSON report includes state words, rank, correction counts, padding, and the verified checksum. Keep input and output paths distinct. For another challenge capture: The current transmitter takes a

```bash
python3 solve.py /path/to/capture.wav
```

**Expected:** output paths distinct.

### analysis: 4. Read the recording without losing framing

The challenge emits a canonical 44-byte WAV header. A 16-bit sample consumes two bytes, so each physical symbol occupies 4,096 bytes of sample data. For a WAV of length L: All divisions except the explicit floor must be exact. Padding must be zero, one, or two labels. The solver checks those constraints, both WAV length fields, the PCM format, and the transmitter's 8–4096-byte payload range before solving. For the included baseline: The total duration is about 29.013 seconds. Only the first 15 p

**Expected:** physical_symbols = (L − 44) / 4096
data_symbols     = physical_symbols − 8
RS_blocks        = data_symbols / 7
source_labels    = RS_blocks × 3
frame_bytes      = floor(source_labels / 8)
padding_labels   = source_labels − frame_bytes × 8
payload_bytes    = frame_bytes − 4
...
680 physical symbols
  8 calibration symbols
672 encoded data symbols = 96 RS blocks × 7
288 source labels        = 96 RS blocks × 3
 36 frame bytes          = 32 payload bytes + 4 CRC bytes
  0 padding labels

### exploitation: 6. Matched filters recover both selector and sign

For normalized samples y[n] from one physical symbol, compute four signed correlations and four template energies: $$c_k=\sum_n y[n]g_k[n],\qquad E_k=\sum_n g_k[n]^2.$$ The detector picks: $$\hat k=\operatorname*{arg\,max}_k\<REDACTED_FLAG>{E_k}.$$ The square makes detection independent of polarity; dividing by template energy accounts for slightly different template norms. Equivalently, for each template, fit a real amplitude â=cₖ/Eₖ and choose the fit that reduces squared residual error the most.

```python
physical_phase = 0 if correlation[selected_kind] >= 0 else 1
```

### analysis: Undo the physical permutation

The encoder chooses chirp kind with PERMUTATION[c >> 1], where c is an encoded three-bit physical label. The detected polarity is c & 1. The inverse permutation is [1,3,0,2], so: At this point we have encoded physical labels. Their two selector bits are not yet direct PRNG output bits: Reed–Solomon encoding mixes source labels.

```python
label = (inverse[detected_kind] << 1) | physical_phase
```

**Expected:** output bits: Reed–Solomon encoding mixes source labels.

### analysis: 7. Correct the physical labels with RS(7,3)

Group the data labels into blocks of seven. The transmitter starts each block with three source labels a₀,a₁,a₂ and sends evaluations of: $$f(x)=a_0+a_1x+a_2x^2$$ at the seven nonzero field elements represented by integers 1..7. These operations are over GF(8). Each element is a binary polynomial of degree below three. Field addition is XOR; multiplication is polynomial multiplication reduced modulo x³+x+1. For example: Integer arithmetic modulo eight would give the wrong result. gf8_mul() shift

**Expected:** 2 represents x
4 represents x²
2 × 4 = x³ = x + 1 = 3 in GF(8)
...
coefficients [1,2,3] → codeword [0,2,3,3,2,0,1]

### analysis: Why two wrong symbols can always be corrected

The difference between distinct degree-two polynomials is a nonzero polynomial of degree at most two, so it has at most two field roots. Consequently, distinct codewords agree in at most two positions and differ in at least five. The code's minimum Hamming distance is five. A received word within distance two of one codeword cannot be within distance two of another: that would put those codewords at distance at most four. Thus bounded-distance decoding is unambiguous for any two symbol substitut

```python
distance = np.count_nonzero(codewords != received_block, axis=1)
candidates = np.flatnonzero(distance <= 2)
```

### analysis: 8. Expose the linear generator observations

After RS decoding, source label sᵢ has the layout: For each real logical symbol the transmitter calls next_bit() three times: first uᵢ, then vᵢ, then the hidden hᵢ. The generator advances before each output is sampled. That timing and the hidden third call both matter. The state transition, with four unsigned 32-bit words, is: Its output after the update is: The transition comes from the authors' xoshiro128 reference implementation. This challenge replaces the reference arithmetic output with a

```python
t = (b << 9) & 0xffffffff
c ^= a
d ^= b
b ^= c
a ^= d
c ^= t
d = rol32(d, 11)
```

**Expected:** bit 2: uᵢ   exposed generator output
bit 1: vᵢ   exposed generator output
bit 0: qᵢ   logical differential phase

### analysis: 8. Expose the linear generator observations (command 2)

After RS decoding, source label sᵢ has the layout: For each real logical symbol the transmitter calls next_bit() three times: first uᵢ, then vᵢ, then the hidden hᵢ. The generator advances before each output is sampled. That timing and the hidden third call both matter. The state transition, with four unsigned 32-bit words, is: Its output after the update is: The transition comes from the authors' xoshiro128 reference implementation. This challenge replaces the reference arithmetic output with a

```python
parity(d & 0xA361C95B) ^ parity(b & 0x7D284E13)
```

**Expected:** bit 2: uᵢ   exposed generator output
bit 1: vᵢ   exposed generator output
bit 0: qᵢ   logical differential phase

### analysis: Elimination with integer rows

Represent an augmented equation by a Python integer: The lowest set coefficient bit is the row's pivot. If a row with that pivot already exists, XOR it away. Otherwise store the new independent row. A row that reduces to zero coefficients and RHS one is inconsistent and is rejected. With rank 128 there is a unique initial state. Back-substitute from pivot 127 down to zero; with lowest-bit pivots, any other coefficients in a pivot row refer to already-solved higher bits. Operations are bitwise XO

**Expected:** bits 0..127: coefficient mask
bit 128:    observed right-hand-side bit
...
067369d3  2ef01fb4  6981255b  6e464b93

### analysis: 11. Verify the CRC before accepting a result

The last four frame bytes contain the CRC of the preceding payload bytes, stored little-endian. The reflected polynomial is 0xEDB88320, with initial and final XOR 0xffffffff; this is the standard CRC-32/ISO-HDLC convention. The check value for ASCII 123456789 is 0xcbf43926, and Python's zlib.crc32(payload) matches the transmitter's implementation. For the example: The solver compares them before returning the payload. This is especially useful when excess errors alter phase data while leaving th

**Expected:** payload CRC-32: cb9f9e85
frame trailer: 85 9e 9f cb

## Source

- Repository: `acisoru/ctfcup2026-quals`
- Path: `forensics/chik-chirik/solve/WRITEUP.md`
- Commit: `a2b908b6fc9bcf44bf3aa8bad19b1932a167929c`
- URL: https://github.com/acisoru/ctfcup2026-quals/blob/a2b908b6fc9bcf44bf3aa8bad19b1932a167929c/forensics/chik-chirik/solve/WRITEUP.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
