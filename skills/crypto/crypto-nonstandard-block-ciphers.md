---
id: crypto-nonstandard-block-ciphers
name: Non-AES block ciphers (SM4, GOST, Camellia, XTEA, SPECK, PRESENT)
description: "Recognize and attack less-common block ciphers from constants, S-boxes, and round structure; implement decrypt/encrypt, test weak keys and reduced rounds, and verify against test vectors."
category: crypto
triggers: ["sm4", "gost", "kuznyechik", "magma", "aria cipher", "seed cipher", "camellia", "xtea", "xxtea", "speck", "simon", "present cipher", "feistel", "national cipher", "latin cipher"]
tools: ["python3"]
optional_tools: ["python3", "sage", "z3", "gcc"]
artifacts: []
requires: ["attachment"]
auto: true
trusted: true
priority: 87
network: false
validation: authored
version: 1.0.0
level: advanced
depends_on: [crypto-category-overview, ctf-crypto-classic-ciphers-16-byte-xor-block-cipher-structural-reversal-h4ckc0n-2018]
references: [skill:crypto-category-overview, skill:ctf-crypto-classic-ciphers-16-byte-xor-block-cipher-structural-reversal-h4ckc0n-2018]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
source_type: documentation
source_url: "https://www.rfc-editor.org/rfc/rfc8998"
source_license: "Reference-documentation"
---
# Non-AES block ciphers

Use when a crypto artifact references SM4, GOST/Magma, Kuznyechik, ARIA, SEED, Camellia, XTEA/XXTEA, TEA, SPECK/SIMON, PRESENT, or a custom Feistel/SPN.

## Workflow

1. **Fingerprint constants.** Search the binary/source for S-box prefixes, round constants, and magic values: SM4 S-box starts `d6 90 e9 fe` and FK `a3b1bac6`; AES S-box starts `63 7c 77 7b`; Camellia S-box starts `70 82 2c ec`; Kuznyechik Pi starts `fc ee dd 11`; TEA/XTEA delta `9e3779b9`; PRESENT nibble S-box `c 5 6 b 9 0 a d 3 e f 8 4 7 1 2`. Read the actual S-box from the artifact rather than trusting a guess.
2. **Identify mode and packing.** Determine block size (64/128 bits), key size, endianness, padding, whether it is ECB/CBC/CTR/OFB/CFB, and whether the challenge leaks an IV/nonce or oracle. Check whether rounds are reduced or keys are related/weak.
3. **Implement the primitive.** Use the extracted S-box and key schedule or a trusted library implementation; validate against known test vectors from the spec (for example SM4 `0123456789abcdeffedcba9876543210` key/plaintext -> `681edf34d206965e86b3e94f536e4246`). For Feistel custom ciphers, reconstruct `L/R` update, round function, and subkey order.
4. **Attack the weakness.** Try ECB byte-at-a-time/oracle patterns, weak keys, related keys, integral/square properties, linear/differential distinguishers on reduced rounds, slide attacks on identical round keys, or meet-in-the-middle for double encryption. For XTEA/XXTEA, check integer overflow and endianness bugs.
5. **Verify and document.** Decrypt target ciphertext to a coherent message/marker and record the exact primitive variant, key schedule, test vector, and attack assumption.

## Research basis

- Primary reference: https://www.rfc-editor.org/rfc/rfc8998 (SM4/TLS) and https://www.rfc-editor.org/rfc/rfc7836 (GOST)
- Secondary reference: https://www.rfc-editor.org/rfc/rfc3713 (Camellia)
- Original workflow synthesis; no third-party code or extended text copied.

## Safe local probe

```python
from pathlib import Path

path = Path(r"{attachment}")
data = path.read_bytes()[:2_000_000] if path.is_file() else b""
patterns = {
    "sm4_sbox": bytes.fromhex("d690e9fe"),
    "sm4_fk": bytes.fromhex("a3b1bac6"),
    "aes_sbox": bytes.fromhex("637c777b"),
    "camellia_sbox": bytes.fromhex("70822cec"),
    "kuznyechik_pi": bytes.fromhex("fceedd11"),
    "tea_delta_le": bytes.fromhex("79379e9e"),
    "tea_delta_be": bytes.fromhex("9e3779b9"),
}
hits = [name for name, sig in patterns.items() if sig in data]
lower = data.lower()
for name in [b"sm4", b"gost", b"camellia", b"xtea", b"speck", b"present", b"aria", b"seed"]:
    if name in lower:
        hits.append("text:" + name.decode())
print("artifact:", path.name, "bytes:", len(data), "cipher_signals:", hits)
print("next: extract real s-box/round constants and verify with a spec test vector")
```
