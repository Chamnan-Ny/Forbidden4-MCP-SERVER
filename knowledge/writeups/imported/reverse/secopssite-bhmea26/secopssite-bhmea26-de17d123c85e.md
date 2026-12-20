# extended-license -- BlackHat MEA 2026

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-E5DF1631CCEBE5B4`
> Repository: secopssite/BHMEA26
> Original path: reversing/extended-license.md
> Source: https://github.com/secopssite/BHMEA26/blob/7e278d8e33cd04d0400bafc796f344bdaf561650/reversing/extended-license.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `dynamic_analysis`
**Platform:** Unknown
**Difficulty:** hard

## Description

A heavily-obfuscated 34 MB ELF: license logic hides in encrypted, SIGTRAP-dispatched shellcode, decrypted by an eBPF program, validated by a clmul/float Feistel and a seccomp syscall oracle. Under all the noise the core is simple: flag = AES-256-ECB-decrypt(CT, SHA256("BHLCNS_" + Feistel_dec(E, seed(username)) + "!" + username)). The flag depends entirely on the exact licensed username, which is external input — here it's xorionxarcheryxseedx.

## Concept

A heavily-obfuscated 34 MB ELF: license logic hides in encrypted, SIGTRAP-dispatched shellcode, decrypted by an eBPF program, validated by a clmul/float Feistel and a seccomp syscall oracle. Under all the noise the core is simple: flag = AES-256-ECB-decrypt(CT, SHA256("BHLCNS_" + Feistel_dec(E, seed(username)) + "!" + username)). The flag depends entirely on the exact licensed username, which is external input — here it's xorionxarcheryxseedx.

## Objective

Reproduce the documented solution for extended-license -- BlackHat MEA 2026 and recover the flag.

## Prerequisites

- Install: sudo apt install -y python3 python3-pip gdb && pip3 install pycryptodome unicorn capstone

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- The mechanism (reversed)
- Solution — compute the flag
- Solution — compute the flag (command 2)
- Solution — compute the flag (command 3)

## Tools

python, gdb, file, pycryptodome

## Phases

### analysis: The mechanism (reversed)

Username source: getenv("SUDO_USER") (else SUDO_UID→getpwuid, else /proc/self/loginuid), rejecting root — freely settable via SUDO_USER. eBPF qh: linear stage-decryptor out[p] = KS[p] ^ in[p] ^ in[p-1]. License transform: 4-round clmul/float Feistel keyed by seed(u) = XOR of the four 64-bit words of SHA256(username padded to 20 bytes), invertible → body = decrypt64(E, seed(u)) for any username; E is a recovered 64-byte constant. Gate (confirmed by Unicorn emulation with fixed rdtsc): crc32(U) ^

```bash
python3 -c "print(open('challenge','rb').read()[0x2111850:0x2111850+80].hex())"   # CT
# emulate the license shellcode chunk with Unicorn (emu.py) to recover E and confirm the gate
```

### flag_recovery: Solution — compute the flag

The flag needs the exact licensed username. It is not in the binary; it's xorionxarcheryxseedx (20 chars — which is why brute force never reaches it). Sanity: With model2.py (the reversed Feistel) alongside: (Alternatively run the real binary: SUDO_USER=xorionxarcheryxseedx ./challenge + the forged license — but the offline script needs no eBPF privileges.)

```bash
python3 -c "import zlib; print(hex(zlib.crc32(b'xorionxarcheryxseedx')))"
# -> 0xbf2b0fa2  (matches the compare constant; edx was 0x14 at the intended run)
```

### flag_recovery: Solution — compute the flag (command 2)

The flag needs the exact licensed username. It is not in the binary; it's xorionxarcheryxseedx (20 chars — which is why brute force never reaches it). Sanity: With model2.py (the reversed Feistel) alongside: (Alternatively run the real binary: SUDO_USER=xorionxarcheryxseedx ./challenge + the forged license — but the offline script needs no eBPF privileges.)

```python
# flagcalc.py
import hashlib, struct, model2
from Crypto.Cipher import AES
E  = bytes.fromhex("5865ae6b9ab3837b261c1051d1bb1ee69e5d9ae4580d42f1d867ca7d9d9229e3"
                   "8fb236f04e2012894f66f96f573ef8b00ec30ceb7388b9684a38ee408c9e7504")
CT = bytes.fromhex("31626a4c1711dc1fcc173205c2729abb1a907327200c282ea02098de9eb82c92"
                   "8078ce25fb037a86dea668508afee0ced177c38f695211389b249387bba520c7"
                   "73ea5b380200569a86b83f171a093d79")[:80]
def seed_of(u):
    pad = (u.encode() + b"\x00"*20)[:20]
    q = struct.unpack("<4Q", hashlib.sha256(pad).digest())
    return q[0]^q[1]^q[2]^q[3]
U    = "xorionxarcheryxseedx"
body = model2.decrypt64(E, seed_of(U))
key  = hashlib.sha256(b"BHLCNS_" + body + b"!" + U.encode()).digest()
print(AES.new(key, AES.MODE_ECB).decrypt(CT))
```

### flag_recovery: Solution — compute the flag (command 3)

The flag needs the exact licensed username. It is not in the binary; it's xorionxarcheryxseedx (20 chars — which is why brute force never reaches it). Sanity: With model2.py (the reversed Feistel) alongside: (Alternatively run the real binary: SUDO_USER=xorionxarcheryxseedx ./challenge + the forged license — but the offline script needs no eBPF privileges.)

```bash
python3 flagcalc.py
# b"<REDACTED_FLAG>\x07..."
```

### analysis: Official detail (from the author writeup)

The username feeds the PRNG/Feistel path to produce the selector value; the license prefix plus username hash into the AES key. Once the static cBPF-selected payload constraint is satisfied, the embedded ciphertext decrypts. (Our SHA256("BHLCNS_"+body+"!"+U) formula is the same key up to the license[:120] truncation — it produced the correct flag.)

**Expected:** Staging        : SIGTRAP shellcode
Selector       : static cBPF
License grammar: BHLCNS_ || payload || ! || extension
Key            : SHA-256(license[:120] + username)
Cipher         : AES-ECB

## Source

- Repository: `secopssite/BHMEA26`
- Path: `reversing/extended-license.md`
- Commit: `7e278d8e33cd04d0400bafc796f344bdaf561650`
- URL: https://github.com/secopssite/BHMEA26/blob/7e278d8e33cd04d0400bafc796f344bdaf561650/reversing/extended-license.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
