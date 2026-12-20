# crackme polri ~ SMC, modulo 5, trus flag kebuka dari belakang

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-21E23A8371CDA0C7`
> Repository: infiniti-ux/CTF-POLRI-26-WU
> Original path: forensic/sideman/README.md
> Source: https://github.com/infiniti-ux/CTF-POLRI-26-WU/blob/bfa515b01efc67fa360672f3224e59e9e0b7e952/forensic/sideman/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** CTF POLRI 26 WU
**Difficulty:** 

## Description

Dapet biner crackme_polri ELF 64-bit, stripped. Buka di IDA Free, langsung terasa aneh: area yang keliatan kayak fungsi checker isinya sampah / pola aneh, bukan logic flag yang bersih. Pas ditelusuri lebih dalam, ternyata ini Self-Modifying Code (SMC). Fungsi pengecek flag-nya terenkripsi di memori, baru didekripsi pas runtime lewat mmap() + mprotect(). Jadi static analysis doang nggak cukup harus liat gimana dia nge-decrypt dirinya sendiri dulu.

## Concept

Dapet biner crackme_polri ELF 64-bit, stripped. Buka di IDA Free, langsung terasa aneh: area yang keliatan kayak fungsi checker isinya sampah / pola aneh, bukan logic flag yang bersih. Pas ditelusuri lebih dalam, ternyata ini Self-Modifying Code (SMC). Fungsi pengecek flag-nya terenkripsi di memori, baru didekripsi pas runtime lewat mmap() + mprotect(). Jadi static analysis doang nggak cukup harus liat gimana dia nge-decrypt dirinya sendiri dulu.

## Objective

Reproduce the documented solution for crackme polri ~ SMC, modulo 5, trus flag kebuka dari belakang and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- jejak di IDA: `0xCCCCCCCCCCCCCCCD
- ambil payload, dekripsi
- logic checker (3 tahap)
- reverse dari belakang

## Tools

python, objdump

## Phases

### analysis: jejak di IDA: `0xCCCCCCCCCCCCCCCD`

Di sekitar loc_1270 keliatan konstanta: Ini pola klasik optimasi GCC buat modulo 5 (i % 5). Compiler sering ganti division/modulo pake magic multiply. Artinya kunci XOR-nya kemungkinan 5 byte, diulang-ulang (rolling key).

**Expected:** 0xCCCCCCCCCCCCCCCD

### analysis: ambil payload, dekripsi

Gue ambil 352 byte encrypted payload dari binernya, trus dekripsi pake kunci 5-byte (hasil dari analisis modulo / key schedule SMC-nya) sampai dapet blob bersih: Disassemble pake objdump: Dari situ baru keliatan logic aslinya.

```bash
objdump -D -b binary -m i386:x86-64 fungsi_rahasia.bin | less
```

**Expected:** fungsi_rahasia.bin

### analysis: logic checker (3 tahap)

Input 16 karakter diolah berurutan sebelum dibandingkan ke array ciphertext: 1. XOR sama 0x5A 2. Tambah i * 3 (i = index 0..15) 3. ROL 2 (rotate left 2 bit) Kurang lebih: Ciphertext yang di-compare:

```python
encrypted_flag = [
    0x24, 0x68, 0x7C, 0x38, 0xDD, 0x60, 0x5C, 0x78,
    0x0A, 0x80, 0xDC, 0x2E, 0x3A, 0xF4, 0x96, 0xA2,
]
```

**Expected:** out[i] = ROL2( (in[i] ^ 0x5A) + (3 * i) )

### analysis: reverse dari belakang

Balikin urutannya: 1. ROR 2 (balikin ROL 2) 2. kurang i * 3 3. XOR 0x5A lagi Jalanin → flag ketemu.

```python
encrypted_flag = [
    0x24, 0x68, 0x7C, 0x38, 0xDD, 0x60, 0x5C, 0x78,
    0x0A, 0x80, 0xDC, 0x2E, 0x3A, 0xF4, 0x96, 0xA2,
]

flag = ""
for i, val in enumerate(encrypted_flag):
    # balikin ROL 2 -> ROR 2
    val = ((val >> 2) | (val << 6)) & 0xFF
    # balikin + (i * 3)
    val = (val - (3 * i)) & 0xFF
    # balikin XOR 0x5A
    val ^= 0x5A
    flag += chr(val)

print(f"Flag: <REDACTED_FLAG>}}")
```

## Source

- Repository: `infiniti-ux/CTF-POLRI-26-WU`
- Path: `forensic/sideman/README.md`
- Commit: `bfa515b01efc67fa360672f3224e59e9e0b7e952`
- URL: https://github.com/infiniti-ux/CTF-POLRI-26-WU/blob/bfa515b01efc67fa360672f3224e59e9e0b7e952/forensic/sideman/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
