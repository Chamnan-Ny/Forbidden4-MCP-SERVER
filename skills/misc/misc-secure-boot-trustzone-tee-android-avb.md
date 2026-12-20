---
id: misc-secure-boot-trustzone-tee-android-avb
name: Secure Boot, TrustZone/TEE, and Android Verified Boot
description: "Analyze UEFI Secure Boot keys/variables, TrustZone/TEE/OP-TEE artifacts, Apple SEP, Android AVB/vbmeta, and boot-chain verification for misconfigurations, key leaks, or bypasses in authorized labs."
category: misc
triggers: ["secure boot", "trustzone", "optee", "tee", "android verified boot", "avb", "vbmeta", "apple sep", "bootloader unlock", "efi variables", "dbx"]
tools: ["python3"]
optional_tools: ["python3", "efitools", "sbctl", "openssl", "avbtool", "veritysetup", "optee", "jadx", "strings", "binwalk"]
artifacts: []
requires: ["attachment"]
auto: true
trusted: true
priority: 89
network: false
validation: authored
version: 1.0.0
level: advanced
depends_on: [misc-category-overview, reverse-firmware-iot-uefi-chain]
references: [skill:misc-category-overview, skill:reverse-firmware-iot-uefi-chain]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
source_type: documentation
source_url: "https://source.android.com/docs/security/features/verifiedboot"
source_license: "Reference-documentation"
---
# Secure Boot, TrustZone/TEE, and Android Verified Boot

Use for authorized firmware/boot image analysis, lab devices, or CTF artifacts.

## Workflow

1. **Map the boot chain.** UEFI Secure Boot: `PK`, `KEK`, `db`, `dbx`, `SetupMode`, signed `.efi` images, PCR 7 measurements, and `MokList`. Android: bootloader lock state, `vbmeta`/AVB descriptors, partition hashes, rollback index, dm-verity tree, and `avb_verify`. TrustZone/TEE: secure monitor, OP-TEE OS/TA binaries, SMC calls, shared memory, and RPMB. Apple: BootROM/LLB/iBoot, APTicket, IMG4, SEP, and personalization.
2. **Extract and inspect artifacts.** Unpack firmware images, parse signatures/certificates with OpenSSL, inspect EFI variables (`.var`/`VARS`), vbmeta/AVB descriptors, device tree/ACPI tables, and OP-TEE TA headers (`ta_head`, UUID, version, flags). Look for test/debug keys, unlocked devices, unsigned/debug TAs, permissive SELinux, and secrets in TA/firmware strings.
3. **Analyze verification logic.** Compare verified vs unverified boot paths, check rollback index/anti-rollback, custom key enrollment (`setup_mode`/`mokutil`), `dbx` gaps, AVB `flags`/`disable_verification`, `dm-verity` root hash, and OP-TEE TA signature enforcement. On a lab device, test whether custom keys or `fastboot flashing unlock` are allowed.
4. **Exploit only in lab.** For CTF images, patch a copy and validate signature bypass or key extraction, or recover the challenge secret from a TA/firmware/boot image without modifying real devices. Document exact key IDs/hashes and verification results.
5. **Evidence.** Record image offsets, certificate subjects/hashes, EFI variable state, AVB descriptor values, TA UUID/version, and proof from a lab/emulated boot. Distinguish test-key/engineering builds from production configs.

## Research basis

- Primary reference: https://source.android.com/docs/security/features/verifiedboot and https://source.android.com/docs/security/features/trusty
- Secondary reference: https://learn.microsoft.com/en-us/windows-hardware/design/device-experiences/oem-secure-boot and https://optee.readthedocs.io/
- Original workflow synthesis; no third-party code or extended text copied.

## Safe local probe

```python
from pathlib import Path

path = Path(r"{attachment}")
data = path.read_bytes()[:2_000_000] if path.is_file() else b""
lower = data.lower()
terms = [b"vbmeta", b"avb", b"secureboot", b"secure boot", b"optee", b"trustzone", b"ta_head", b"pk", b"kek", b"image auth"]
hits = [t.decode() for t in terms if t in lower]
print("artifact:", path.name, "size:", path.stat().st_size if path.is_file() else 0, "boot_signals:", hits)
print("next: parse signatures/descriptors/TA headers; verify chain-of-trust against supplied keys")
```
