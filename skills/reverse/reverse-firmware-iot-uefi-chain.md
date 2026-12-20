---
id: reverse-firmware-iot-uefi-chain
name: Firmware, IoT, UEFI, and embedded device chain
description: "Extract and analyze firmware images, root filesystems, UEFI/secure boot, RTOS/PLC targets, then emulate/fuzz and validate vulnerabilities."
category: reverse
triggers: ["firmware", "uefi", "u-boot", "uboot", "iot", "router", "spi", "flash", "secure boot", "plc", "rtos", "embedded", "binwalk", "squashfs"]
tools: ["python3"]
optional_tools: ["binwalk", "unsquashfs", "ubireader", "jefferson", "chipsec", "firmadyne", "qemu-system-arm", "qemu-system-mips", "ghidra", "afl-fuzz"]
artifacts: []
requires: ["attachment"]
auto: true
trusted: true
priority: 87
network: false
validation: authored
version: 1.0.0
level: advanced
depends_on: [reverse-category-overview, gap-reverse-firmware]
references: [skill:reverse-category-overview, skill:gap-reverse-firmware]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
source_url: "https://github.com/zhaoxuya520/reverse-skill"
source_license: "MIT"
---
# Firmware, IoT, UEFI, and embedded device chain

Use for firmware blobs, router/IoT images, SPI/Flash dumps, UEFI updates, and
embedded protocol targets in an authorized lab.

## Workflow

1. **Acquisition and layout**: identify container/header magic (U-Boot uImage,
   FIT, TRX, DLOB, FDT, UEFI firmware volume, SquashFS/CramFS/JFFS2/UBIFS),
   partition table, compression, endianness, and architecture. Parse headers
   before blindly carving.
2. **Unpack**: use binwalk/unsquashfs/UBI tools where installed; if encrypted
   or custom-obfuscated, locate bootloader/OTA decrypt routine and extract key
   or emulate the first-stage loader.
3. **Static analysis**: inspect init scripts, web/management daemons, services,
   hardcoded keys, update signature checks, `/etc` credentials, setuid helpers,
   kernel config, UEFI boot policies/SMM/drivers. Cross-reference architecture
   and mitigations.
4. **Emulate**: run single binaries with QEMU user mode plus a matching sysroot;
   for full-system firmware use QEMU/Firmadyne/NVRAM stubs and intercept MMIO
   or watch for crashes. For UEFI inspect boot chain/secure boot/SPI protection.
5. **Dynamic/fuzz**: route service traffic through a local proxy, exercise
   parsers with AFL++ QEMU mode, and triage crashes into primitives.
6. **Verify** exploit or signature bypass on a local copy; capture chip/SPI/
   UART/JTAG evidence or command transcript.

## Guardrails

Never flash or modify real hardware outside authorized lab ownership. Keep
original image hashes and extracted artifact manifest.

## Research basis

- Source lead: https://github.com/zhaoxuya520/reverse-skill (MIT)
- Distilled and adapted for CTF Hunter's tool and evidence model; no third-party scripts were copied or executed.

## Safe local triage

```python
import shutil
from pathlib import Path

target = Path(r"{attachment}")
terms = ["firmware", "squashfs", "uimage", "uboot", "uefi", "flash", "rootfs", "busybox", "kernel", "jffs2", "cramfs"]
optional = ["binwalk", "unsquashfs", "ubireader", "jefferson", "chipsec", "firmadyne", "qemu-system-arm", "qemu-system-mips", "ghidra", "afl-fuzz"]
data = target.read_bytes()[:2_000_000] if target.is_file() else b""
lower = data.lower()
text = lower.decode("utf-8", errors="ignore")
hits = [term for term in terms if term.lower().encode() in lower or term.lower() in text]
print("artifact:", target.name, "bytes:", len(data), "signal_hits:", hits)
print("available_helpers:", {name: bool(shutil.which(name)) for name in optional})
```
