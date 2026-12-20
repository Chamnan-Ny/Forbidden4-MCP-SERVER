---
id: reverse-avr-xtensa-esp32-firmware
name: AVR, Xtensa/ESP32, and microcontroller firmware reversing
description: "Analyze AVR/Arduino and Xtensa/ESP32/ESP8266 firmware images, flash layouts, bootloaders, eFuses, secure boot/flash encryption, and peripheral protocols; emulate or cross-disassemble validation logic."
category: reverse
triggers: ["avr", "arduino", "attiny", "atmega", "xtensa", "esp32", "esp8266", "espressif", "firmware flash", "efuse", "nvs"]
tools: ["python3"]
optional_tools: ["python3", "avr-objdump", "avr-gdb", "simavr", "esptool.py", "xtensa-esp32-elf-objdump", "radare2", "rizin", "binwalk", "strings"]
artifacts: []
requires: ["attachment"]
auto: true
trusted: true
priority: 88
network: false
validation: authored
version: 1.0.0
level: advanced
depends_on: [reverse-category-overview, reverse-firmware-iot-uefi-chain]
references: [skill:reverse-category-overview, skill:reverse-firmware-iot-uefi-chain]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
source_type: documentation
source_url: "https://docs.espressif.com/projects/esp-idf/en/latest/esp32/"
source_license: "Reference-documentation"
---
# AVR, Xtensa/ESP32, and microcontroller firmware reversing

Use for authorized MCU firmware dumps, flash images, or CTF firmware artifacts.

## Workflow

1. **Identify MCU and flash layout.** AVR images are usually raw flash with vectors at 0x0 and `.text`/`.data`/`.eeprom`; ESP32 images have a bootloader at offset 0x1000/0x0, partition table at 0x8000 (magic `0xAA 0x50`), app partitions, NVS, OTA data, and optional SPIFFS/LittleFS. `esptool.py image_info`/`merge_bin` and `binwalk` reveal segments, flash size/mode, and checksums.
2. **Disassemble with correct ISA.** Use `avr-objdump -D -m avr` for AVR (Harvard architecture, separate program/data space, 16/32-bit instructions, I/O vs SRAM addresses) or Xtensa/ESP disassembler (`xtensa-esp32-elf-objdump`, rizin/radare2 with xtensa plugin). For stripped firmware, identify reset/interrupt vectors, `setup/loop`, and peripheral register accesses.
3. **Recover configuration and secrets.** Inspect NVS/partition data, eFuses (flash encryption/secure boot keys/disable), device keys, Wi-Fi credentials, MQTT endpoints, and bootloader logs. Check whether flash encryption/Secure Boot v2 is enabled; if not, extract or patch a copy. For AVR, inspect EEPROM/fuse bits/lock bits.
4. **Analyze logic or emulate.** Trace peripheral I/O (UART/SPI/I2C/GPIO/ADC/PWM), protocol handlers, and checker routines; emulate with simavr/QEMU or write a Python model. If firmware decrypts an on-device challenge, recover the key/algorithm and verify with a test vector.
5. **Evidence.** Record image offsets, partition table entries, eFuse/security state, addresses/disassembly around the checker, and verified output. Do not flash/modify real hardware outside the lab.

## Research basis

- Primary reference: https://docs.espressif.com/projects/esp-idf/en/latest/esp32/ (ESP-IDF, partitions, secure boot/flash encryption)
- Secondary reference: https://www.microchip.com/en-us/products/microcontrollers/8-bit-mcus/avr-mcus (AVR architecture/tools)
- Original workflow synthesis; no third-party code or extended text copied.

## Safe local probe

```python
from pathlib import Path

path = Path(r"{attachment}")
data = path.read_bytes()[:2_000_000] if path.is_file() else b""
lower = data.lower()
terms = [b"esp32", b"xtensa", b"arduino", b"avr", b"nvs", b"partition", b"esptool", b"efuse", b"spiffs"]
hits = [term.decode() for term in terms if term in lower]
ptable = bytes.fromhex("aa50") in data
print("artifact:", path.name, "size:", path.stat().st_size if path.is_file() else 0, "mcu_signals:", hits, "partition_table_magic:", ptable)
print("next: esptool image_info/binwalk, identify flash offsets, disassemble with matching ISA, inspect NVS/eFuse")
```
