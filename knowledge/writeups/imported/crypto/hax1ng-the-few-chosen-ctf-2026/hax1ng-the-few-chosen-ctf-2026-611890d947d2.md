# cer frumos

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-5EE6E377B7809CED`
> Repository: hax1ng/the-few-chosen-ctf-2026
> Original path: crypto/cer-frumos/README.md
> Source: https://github.com/hax1ng/the-few-chosen-ctf-2026/blob/05d15b328273d9b78e4d1a7f661c9691d075a513/crypto/cer-frumos/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `aes`
**Platform:** Unknown
**Difficulty:** 

## Description

We get a single Python script (test.py) and its output (out.txt). The script seeds Python's random module with a random 128-bit value, prints 625 partial outputs of the PRNG, then derives an AES key and IV from *later* PRNG outputs and encrypts the flag. The ciphertext is the last line of out.txt. The seed itself is unknown, so we can't just replay the RNG. But we're handed a *lot* of PRNG output before the key/IV are drawn — and that's the whole game.

## Concept

Reproduce the documented solution for cer frumos and recover the flag.

## Objective

Reproduce the documented solution for cer frumos and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 3/3 snippets parsed; none executed.

## Indicators

- Exploitation
- Exploitation (command 2)
- Exploitation (command 3)
- Flag

## Tools

python, pycryptodome, z3

## Phases

### exploitation: Exploitation

The full solver is in solve.py. The pieces: 1. Model temper and twist as Z3 bit-vector expressions. These mirror CPython's _randommodule.c exactly — same constants, same in-place twist over the 624-word array: The twist function reproduces the three-part loop from CPython (kk over [0, N-M), [N-M, N-1), then the wraparound word), applying MATRIX_A when the low bit is set. 2. Generate symbolic tempered outputs far enough ahead. Starting from 624 symbolic state words s0..s623, we produce tempered w

```python
def temper(y):
    y = y ^ LShR(y, 11)
    y = y ^ ((y << 7) & 0x9D2C5680)
    y = y ^ ((y << 15) & 0xEFC60000)
    return y ^ LShR(y, 18)
```

**Expected:** outputs far enough ahead.

### exploitation: Exploitation (command 2)

The full solver is in solve.py. The pieces: 1. Model temper and twist as Z3 bit-vector expressions. These mirror CPython's _randommodule.c exactly — same constants, same in-place twist over the 624-word array: The twist function reproduces the three-part loop from CPython (kk over [0, N-M), [N-M, N-1), then the wraparound word), applying MATRIX_A when the low bit is set. 2. Generate symbolic tempered outputs far enough ahead. Starting from 624 symbolic state words s0..s623, we produce tempered w

```python
s.add(words[3 * i] == (leaked & MASK32))            # low 32 bits = word 3i
s.add(Extract(31, 16, words[3 * i + 1]) == (leaked >> 32))  # high 16 bits = top of word 3i+1
```

**Expected:** outputs far enough ahead.

### exploitation: Exploitation (command 3)

The full solver is in solve.py. The pieces: 1. Model temper and twist as Z3 bit-vector expressions. These mirror CPython's _randommodule.c exactly — same constants, same in-place twist over the 624-word array: The twist function reproduces the three-part loop from CPython (kk over [0, N-M), [N-M, N-1), then the wraparound word), applying MATRIX_A when the low bit is set. 2. Generate symbolic tempered outputs far enough ahead. Starting from 624 symbolic state words s0..s623, we produce tempered w

```python
predicted = [model.eval(words[i], ...).as_long() for i in range(1875, 1889)]
key_seed = predicted[10] | (predicted[11] << 32)
iv_seed  = predicted[12] | (predicted[13] << 32)
```

**Expected:** outputs far enough ahead.

### flag_recovery: Flag

Running the solver recovers the two seeds and decrypts the ciphertext: 

Documented artifact:
constraints ready; solving 30000 leaked bits
sat
predicted words: 43aad27e 260e96b0 ... 26774486 82d54b70
key seed: 4364408293663289775
iv seed: 9427524340023772294
plaintext hex: 5446434354467b...7665727a756c69757d
plaintext repr: b''

## Lessons Learned

- MT19937 (Python random) is not a CSPRNG. If you can observe enough output, you can
- Partial/awkward outputs still leak enough. You don't need clean 32-bit words. Here each
- Model the exact reference implementation. CPython's in-place twist and the post-seed
- Z3 handles MT recovery as linear algebra. Because temper and twist are XOR/shift/mask,

## Source

- Repository: `hax1ng/the-few-chosen-ctf-2026`
- Path: `crypto/cer-frumos/README.md`
- Commit: `05d15b328273d9b78e4d1a7f661c9691d075a513`
- URL: https://github.com/hax1ng/the-few-chosen-ctf-2026/blob/05d15b328273d9b78e4d1a7f661c9691d075a513/crypto/cer-frumos/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
