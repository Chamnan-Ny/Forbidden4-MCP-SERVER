# solution

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-72B0028E352535FE`
> Repository: project-sekai-ctf/sekaictf-2026
> Original path: reverse/Chibile/solution/solve.py
> Source: https://github.com/project-sekai-ctf/sekaictf-2026/blob/e35651f972e1c4f355c18427b3063a9ac98fb2cd/reverse/Chibile/solution/solve.py
> License: GPL
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** Sekaictf 2026
**Difficulty:** 

## Description

!/usr/bin/env python3 ---- RECOVERED by reversing the two AC binaries ----------------------------- ---- RECOVERED from the gate/attestation code in the binaries --------------- ---- RECOVERED from the game's networking code (net.c) -----------------------

## Concept

!/usr/bin/env python3 ---- RECOVERED by reversing the two AC binaries ----------------------------- ---- RECOVERED from the gate/attestation code in the binaries --------------- ---- RECOVERED from the game's networking code (net.c) -----------------------

## Objective

Use the documented solution script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- solution
- reverse_engineering
- Python

## Tools

python

## Phases

### analysis: Review the documented script

!/usr/bin/env python3 ---- RECOVERED by reversing the two AC binaries ----------------------------- ---- RECOVERED from the gate/attestation code in the binaries --------------- ---- RECOVERED from the game's networking code (net.c) -----------------------

**Expected:** The script's inputs and assumptions match the target.

### exploitation: solution

Run the documented solution script with challenge-specific values.

```python
#!/usr/bin/env python3
import os, sys, json, time, struct, socket, hashlib, hmac
from cryptography.hazmat.primitives import hashes, padding
from cryptography.hazmat.primitives.asymmetric import padding as ap, rsa
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes

HERE = os.path.dirname(os.path.abspath(__file__))
GAME = os.path.join(HERE, "..", "dist", "chibile.exe")   # the clean game (handout)

# ---- RECOVERED by reversing the two AC binaries -----------------------------
BK_UM = bytes.fromhex("9a47d31eb8056cf283217eca4d901b665fe80ab377c429d13ca6528b14ff9d70")  # in eac_nocrt.dll
BK_KM = bytes.fromhex("4e912cd763ba18ef057ac3398651fd20a8146dbf429ed037cb60851cf32974ae")  # in eac_shield.sys
R1    = bytes.fromhex("859ad66dfabdb0acd65ce3d0c6c3e6df8dc212bfe7565f076b6be00ef415ea97")  # DLL runtime .text sha256

# ---- RECOVERED from the gate/attestation code in the binaries ---------------
DOMAIN = b"CHIBILE-GATE-V1"                       # gate KDF key
EBX, ECX, EDX = 0x756e6547, 0x6c65746e, 0x49656e69  # "GenuineIntel" cpuid leaf-0 (fixed in build)
CLIENT_BUILD = "CHIBILE-R3-20260615"

# ---- RECOVERED from the game's networking code (net.c) -----------------------
RSA_MOD = bytes([
 0xD4,0x60,0xCE,0x91,0x8E,0x98,0x98,0xC8,0xDA,0xB3,0xFB,0x40,0x6B,0xC6,0xC7,0x06,
 0x5E,0xA1,0x8A,0x6D,0x9A,0xDC,0x36,0xA7,0xCA,0x9A,0xA0,0xF0,0xFC,0x93,0xDC,0x02,
 0xBF,0x0B,0xA5,0x42,0x37,0xC5,0x1D,0xF0,0xFB,0x5A,0xA5,0xBB,0x1C,0x9D,0x50,0xE9,
 0x55,0x53,0x6A,0x90,0x65,0x78,0xF5,0xC5,0x8F,0x45,0x61,0xC4,0x84,0xFB,0xCF,0x63,
 0x23,0xEB,0x1A,0xCB,0x05,0x70,0x72,0xA3,0x7F,0x89,0xD8,0x1A,0xCB,0xD0,0x3A,0xE4,
 0xC7,0xED,0x31,0x95,0xFE,0xED,0xCB,0x17,0x00,0x6C,0x43,0x50,0xC2,0xEE,0xD2,0x89,
 0x07,0x90,0x46,0x7E,0x42,0xD0,0xB9,0x8B,0x26,0x3A,0x90,0x1E,0x74,0x18,0x19,0xE3,
 0x9E,0x44,0x5F,0xC2,0x5A,0x19,0xE0,0xBE,0x60,0xDF,0x69,0xFF,0x5C,0x34,0x26,0xBF,
 0xDA,0xA2,0x47,0x6A,0xA7,0xBE,0x84,0xD5,0x74,0x5B,0x02,0xE7,0xD4,0x51,0xA0,0x9F,
 0xEF,0xCF,0x8E,0x73,0xB7,0x9B,0xA1,0x25,0x5B,0x79,0x20,0x2C,0xF4,0x5A,0x8A,0xCF,
 0xFD,0x6E,0xEF,0x59,0xD5,0x00,0xFD,0xD1,0x08,0x12,0x5D,0x8B,0x01,0x64,0x92,0x5D,
 0x8C,0x26,0x58,0xFB,0x9F,0x33,0x45,0x02,0xEC,0x50,0xF6,0x9F,0x85,0x34,0x5B,0x3D,
 0xFA,0xAD,0xB6,0xA2,0x72,0x63,0x55,0x0A,0x65,0x7A,0x38,0x54,0x31,0x71,0x95,0x8B,
 0xA2,0xB8,0x17,0x6A,0xDD,0x73,0x31,0xF7,0xC6,0xBA,0x07,0xD0,0x19,0xEC,0xC7,0xB0,
 0xC0,0x9D,0x0C,0x96,0x3E,0x6F,0x61,0xB0,0x32,0x3E,0xF7,0xC9,0x79,0xD0,0xA5,0xCB,
 0xB3,0xFA,0xC5,0x55,0xF9,0xB6,0xFA,0xC9,0xDA,0x7B,0x2B,0xD4,0xE3,0xB8,0x4B,0xBB])
PUB = rsa.RSAPublicNumbers(0x10001, int.from_bytes(RSA_MOD, "big")).public_key()

# ---- crypto (standard HMAC-SHA256; constructions reversed / from PROTOCOL.md) -
def H(key, *parts):  return hmac.new(key, b"".join(parts), hashlib.sha256).digest()
def u32(x):          return struct.pack("> (8 - n))) & 0xFF
def rotr8(x, n):     return ((x >> n) | (x = len(out): break
            out[pos] ^= b; pos += 1
        ctr += 1
    return bytes(out)
def aes_enc(k, iv, p):
    pad = padding.PKCS7(128).padder(); p = pad.update(p) + pad.finalize()
    e = Cipher(algorithms.AES(k), modes.CBC(iv)).encryptor(); return e.update(p) + e.finalize()
def aes_dec(k, iv, c):
    d = Cipher(algorithms.AES(k), modes.CBC(iv)).decryptor(); pt = d.update(c) + d.finalize()
    u = padding.PKCS7(128).unpadder(); return u.update(pt) + u.finalize()
def roundtrip(host, port, obj, nonce):
    obj = dict(obj); obj["nonce"] = nonce.hex()
    body = json.dumps(obj, separators=(",", ":")).encode()
    ak, mk, xk, iv = os.urandom(32), os.urandom(32), os.urandom(32), os.urandom(16)
    ct = aes_enc(ak, iv, xorlayer(body, xk, nonce))
    rsa_ct = PUB.encrypt(ak + mk + xk + nonce,
                         ap.OAEP(mgf=ap.MGF1(hashes.SHA256()), algorithm=hashes.SHA256(), label=None))
    frame = b"CBL2" + nonce + rsa_ct + iv + ct
    frame += H(mk, frame)
    with socket.create_connection((host, port), timeout=8) as s:
        s.sendall(struct.pack(" 1 else "127.0.0.1"
    port = int(sys.argv[2]) if len(sys.argv) > 2 else 1337

    t0 = cheat_token(game_gate(pe_text_sha256(GAME)))
    nonce = os.urandom(16)
    um = um_attest(dll_gate(t0), nonce)
    km = km_attest(driver_gate(um), nonce)
    print(f"[*] um_attest={um.hex()[:16]}…  km_attest={km.hex()[:16]}…")

    inner = roundtrip(host, port, {"phase": 1, "um_attest": um.hex(), "km_attest": km.hex(),
                                   "pid": os.getpid(), "ts": time.time(), "client_build": CLIENT_BUILD}, nonce)
    if not inner or inner[:4] != b"CBM1":
        raise SystemExit("[!] phase 1 rejected (no material)")
    mat = json.loads(inner[4:].decode())
    print(f"[+] phase 1 ok  sid={mat['sid']}")

    s_um = a_um_decrypt(bytes.fromhex(mat["c_um"]), dk_derive(BK_UM, bytes.fromhex(mat["lh_um"]))).decode()
    s_km = a_km_decrypt(bytes.fromhex(mat["c_km"]), dk_derive(BK_KM, bytes.fromhex(mat["lh_km"]))).decode()
    print(f"[+] recovered secrets  user={s_um}  kernel={s_km}")

    inner = roundtrip(host, port, {"phase": 2, "sid": mat["sid"], "typed_um": s_um,
                                   "typed_km": s_km, "ts": time.time(), "client_build": CLIENT_BUILD}, os.urandom(16))
    if not inner or inner[:4] != b"CBF2":
        raise SystemExit("[!] phase 2 rejected")
    flag = inner[4:]; out = os.path.join(HERE, "flag.png")
    open(out, "wb").write(flag)
    is_png = flag[:8] == bytes([0x89, 0x50, 0x4E, 0x47, 0x0D, 0x0A, 0x1A, 0x0A])
    print(f"[+] FLAG: {len(flag)} bytes, PNG={is_png} -> {out}")

if __name__ == "__main__":
    main()
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `project-sekai-ctf/sekaictf-2026`
- Path: `reverse/Chibile/solution/solve.py`
- Commit: `e35651f972e1c4f355c18427b3063a9ac98fb2cd`
- URL: https://github.com/project-sekai-ctf/sekaictf-2026/blob/e35651f972e1c4f355c18427b3063a9ac98fb2cd/reverse/Chibile/solution/solve.py

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
