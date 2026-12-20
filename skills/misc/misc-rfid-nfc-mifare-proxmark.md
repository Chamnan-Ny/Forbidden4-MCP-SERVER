---
id: misc-rfid-nfc-mifare-proxmark
name: RFID/NFC and MIFARE Classic access-card analysis
description: "Identify LF/HF RFID/NFC cards, parse MIFARE Classic dumps and access bits, select darkside/nested/hardnested/static-nonce attacks, and analyze Ultralight/NTAG/DESFire/EM4100/HID credentials."
category: misc
triggers: ["rfid", "nfc", "mifare", "proxmark", "crypto1", "hardnested", "darkside", "em4100", "hid prox", "ntag", "desfire", "iclass", "access card"]
tools: ["python3"]
optional_tools: ["python3", "proxmark3", "mfoc", "mfcuk", "nfctool", "libnfc", "nfc-list", "flipper"]
artifacts: []
requires: ["attachment"]
auto: true
trusted: true
priority: 88
network: false
validation: authored
version: 1.0.0
level: advanced
depends_on: [misc-category-overview, gap-misc-quantum-mainframe]
references: [skill:misc-category-overview, skill:gap-misc-quantum-mainframe]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
source_type: documentation
source_url: "https://www.nxp.com/docs/en/application-note/AN10833.pdf"
source_license: "Reference-documentation"
---
# RFID/NFC and MIFARE Classic access-card analysis

Use for captured RFID/NFC traces, dump files, access-card challenge artifacts, or firmware with card protocol code.

## Workflow

1. **Separate LF from HF.** 125/134 kHz LF families (EM4100/EM4102, HID Prox, Indala, T5577) are mostly fixed IDs with no cryptographic challenge; 13.56 MHz HF ISO/IEC 14443-A/B includes MIFARE Classic/Ultralight/NTAG/DESFire, ISO 15693 vicinity cards, and EMV. Read the chip type/UID/ATQA/SAK from the capture or Proxmark output before choosing an attack.
2. **Parse MIFARE Classic dumps.** A 1K dump is 1024 bytes (16 sectors x 4 blocks x 16 bytes), 4K is 4096 bytes; each sector trailer holds Key A, access bits, and Key B. Decode access bits to determine read/write permissions and whether data/trailer is writable with known keys. Preserve the full dump hash/UID.
3. **Crypto1 key recovery.** Crypto1 is a 48-bit stream cipher; key recovery attacks depend on card behavior: a weak/exploitable PRNG allows card-only darkside to recover a first key; with one known key, nested attack recovers adjacent sector keys; hardened EV1 cards use random nonces and require hardnested (roughly 1600-2200 nonces); static-nonce/static-encrypted-nonce variants need staticnested or the FM11RF08S attack. Validate recovered keys by reading sectors or emulating a clone in the lab.
4. **Other families.** Ultralight/NTAG pages may be unencrypted or password-protected (PWD/PACK); check lock bits and configuration pages. DESFire uses 3DES/AES with diversified keys and secure messaging; extract keys from the dump/firmware or attack weak diversification. EM4100/HID Prox IDs can be cloned/emulated but verify reader behavior.
5. **Evidence.** Record UID, chip family, ATQA/SAK, keys per sector, attack type, nonce count, access-bit interpretation, and the flag/marker read from a protected block or reader response. Guardrails: only test owned/authorized cards and readers.

## Research basis

- Primary reference: https://www.nxp.com/docs/en/application-note/AN10833.pdf and https://www.nxp.com/docs/en/application-note/AN10969.pdf
- Secondary reference: https://eprint.iacr.org/2024/1275 (MIFARE Classic static encrypted nonce)
- Original workflow synthesis; no third-party code or extended text copied.

## Safe local probe

```python
from pathlib import Path

path = Path(r"{attachment}")
data = path.read_bytes()[:2_000_000] if path.is_file() else b""
size = path.stat().st_size if path.is_file() else 0
text = data.decode("utf-8", errors="ignore").lower()
markers = [term for term in ["mifare", "crypto1", "uid", "sector", "key a", "key b", "em4100", "hid", "ntag", "desfire", "proxmark"] if term in text]
dump_hint = "mifare_classic_1k_or_4k_dump" if size in {1024, 4096} else "unknown"
print("artifact:", path.name, "size:", size, "dump_size_hint:", dump_hint, "text_markers:", markers)
print("next: identify carrier/chip, parse UID/ATQA/SAK, decode sector trailers and access bits")
```
