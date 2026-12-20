---
id: lcg-keystream-oracle-known-plaintext-confirms-the-stream-and-extends-to-the-ciphertext
name: LCG keystream oracle — known plaintext confirms the stream and extends to the ciphertext
description: A small stripped binary implements a 32-bit LCG and XORs the hardcoded known phrase with the LCG output bytes, printing the hex ciphertext. The same LCG keystream (or its continuation) protects a longer flag file. Reversing the entry code reveals the seed, multiplier, increment, and which state bits form each key byte; the known phrase confirms the stream, and extending the LCG decrypts the longer ciphertext.
category: crypto
triggers: [binary repeats a phrase it already knows, oracle output is deterministic and independent of input, sealed file is encrypted with the same generator, entrypoint disassembly is short enough to read by hand, lcg, keystream, oracle, known, plaintext, confirms]
tools: [objdump, readelf, strings, python3]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 50
network: false
validation: tested
source_playbook: lcg-keystream-known-plaintext-oracle
version: 1.0.0
level: advanced
depends_on: [crypto-category-overview]
references: [skill:crypto-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: tested
---
# LCG keystream oracle — known plaintext confirms the stream and extends to the ciphertext

> Converted from a technique playbook. **Draft:** review the commands and
> replace challenge-specific values before setting `auto: true` and
> `trusted: true`.

**Source:** `lcg-keystream-known-plaintext-oracle.json` (`TECH-D445A30D0FB7FBAA`)
**Source validation:** `tested`

## When to use

- binary repeats a phrase it already knows
- oracle output is deterministic and independent of input
- sealed file is encrypted with the same generator
- entrypoint disassembly is short enough to read by hand

## Steps

### 1. Run the oracle and inspect the binary

Run the binary with and without input; if the output is identical, it ignores input and is deterministic. Check the ELF type, sections, and strings for a hardcoded phrase and hex alphabet.

```bash
file oracle
readelf -h oracle
readelf -S oracle
strings -a oracle
printf 'test\n' | ./oracle
timeout 3 ./oracle </dev/null
```

**Expected:** A fixed hex output and a readable known phrase in .data/strings.

### 2. Read the LCG constants and key extraction from the entry point

Disassemble from the entry point. Look for mov-immediate seed/A/C, an imul+add recurrence, a shift/mask that selects key bits, a byte XOR loop, and a hex-printing loop. Tiny static binaries often do everything in _start.

```bash
objdump -d -M intel oracle | head -200
```

**Expected:** seed, A, C, the shift/mask for each key byte, the XOR operand, and the output length.

### 3. Reproduce the keystream and verify it with the known phrase

Implement the LCG exactly as the binary does (mod 2^32), generate one key byte per output byte, and XOR the known phrase. The result must equal the oracle's printed ciphertext; this confirms both the constants and the key-bit selection.

```python
seed=SEED; A=MULT; C=INC; MOD=1<<32
def keystream(n, s=seed):
    out=bytearray()
    for _ in range(n):
        s=(A*s+C)%MOD
        out.append((s>>SHIFT)&0xff)
    return bytes(out)
known=b'KNOWN_PHRASE'
oracle_ct=bytes.fromhex('ORACLE_HEX')
assert bytes(a^b for a,b in zip(known,keystream(len(known))))==oracle_ct
```

**Expected:** The regenerated ciphertext matches the oracle output byte-for-byte.

### 4. Extend the LCG to the sealed file and decrypt

Do not repeat the short keystream. Continue the same LCG for the full ciphertext length (the generator state is continuous), XOR the sealed bytes, and require printable ASCII with the flag prefix.

```python
ct=bytes.fromhex(open('flag.enc').read().strip())
pt=bytes(a^b for a,b in zip(ct,keystream(len(ct))))
print(pt)
assert pt.startswith(b'PREFIX{') and pt.endswith(b'}')
```

**Expected:** A printable flag matching the challenge format.

### 5. Validate both round-trips

Re-encrypt the recovered plaintext and compare it to flag.enc exactly; also re-check the oracle ciphertext from the known phrase. Record the recovered seed and keystream as evidence.

```python
assert bytes(a^b for a,b in zip(pt,keystream(len(pt))))==ct
assert bytes(a^b for a,b in zip(known,keystream(len(known))))==oracle_ct
print('roundtrips ok')
```

**Expected:** Both ciphertexts reproduce exactly.

## Placeholders to review

`SEED`, `MULT`, `INC`, `MOD`, `SHIFT`, `KNOWN_PHRASE`, `ORACLE_HEX`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
