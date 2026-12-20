# Synopsis

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-9EEDF9B797A1C9B9`
> Repository: hackthebox/cyber-apocalypse-ctf-2026
> Original path: hardware/Wireless Connections/README.md
> Source: https://github.com/hackthebox/cyber-apocalypse-ctf-2026/blob/9f0a3510866870cff3447ad1a21645c1c911d753/hardware/Wireless%20Connections/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** Cyber Apocalypse CTF 2026
**Difficulty:** 

## Description

Wireless Connections 8th June 2026 Prepared By: Lean Challenge Author(s): Lean Difficulty: Hard Classification: Official

## Concept

Wireless Connections 8th June 2026 Prepared By: Lean Challenge Author(s): Lean Difficulty: Hard Classification: Official

## Objective

Reproduce the documented solution for Synopsis and recover the flag.

## Prerequisites

- Following the blink_task reference leads to a function at 0x42002ccc. The function shape matches an Arduino setup() routine. After creating functions and renaming the obvious ones, my working labels were as follows. These addresses are not placeholders. The same region in the Listing view contains the custom routines back-to-back. The setup decompile was still full of generic FUN_ names, but the s

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Basic ESP32 flash layout knowledge.
- Basic C and Xtensa assembly understanding.
- Ability to use Ghidra with raw embedded firmware regions.
- Basic scripting skills.

## Tools

curl, python, strings, file, ghidra

## Phases

### exfiltration: What An ESP32 Flash Dump Contains

An ESP32 stores several different regions in SPI flash. A raw dump is not one continuous executable. It is closer to a disk image with small boot/configuration regions and one or more application images. The common regions are listed below. The partition table is the first thing to trust because it tells us where executable code actually lives. ESP-IDF project files can describe partitions in CSV-style definitions, but in flash the table is stored as binary records. The official ESP32-S3 ESP-IDF

**Expected:** bootloader       early boot code near the start of flash
partition table  flash map describing where each region starts
nvs              key/value storage used by ESP-IDF for device settings
app partition    the compiled firmware application
data partitions  filesystems, coredumps, OTA metadata, or erased space

### analysis: What An ESP Application Image Contains

An ESP app partition is also not a normal ELF file. The app image has its own image header, then a list of loadable segments. Each segment gives the values shown below. The names that matter during reversing are listed below. This distinction matters because Ghidra needs the same virtual addresses that the ESP32 uses at runtime. If the app says that strings are loaded at 0x3c0a0020, cross references in code will point there, not to the raw file offset. Espressif documents the ESP32-S3 app image

**Expected:** where the bytes are in the app file
where those bytes should appear in memory
how long the segment is
what memory type it belongs to
...
DROM  data read from flash, usually strings, constants, and read-only arrays
IROM  code executed from flash through the instruction cache
DRAM  initialized writable data
IRAM  code copied into internal RAM for faster or special execution
RTC   tiny low-power memory region used by ESP chips

### analysis: What esptool Gives Us

esptool understands ESP image headers. It is useful before Ghidra because it tells us the segment load addresses and file offsets without guessing. The command used in this writeup is shown below. The segment table from that command is the bridge between the raw bytes and the memory map we create in Ghidra. Reference esptool image-info - ESP32-S3

```bash
esptool --chip esp32s3 image-info /tmp/app0.bin
```

**Expected:** shown below.

### analysis: What Ghidra Needs

Ghidra can analyze raw firmware, but it needs help because there is no ELF loader giving it sections and addresses automatically. The manual process is shown below. When adding memory blocks, the useful Ghidra concept is the Memory Map window. That is where IROM, DROM, and any supporting DRAM blocks are created at their runtime addresses. References Ghidra Student Guide Ghidra Project

**Expected:** 1. import the code segment as raw Xtensa little-endian code
2. set the IROM base address from esptool
3. add DROM as another initialized memory block
4. optionally add the small DRAM block when global pointers matter
5. run auto-analysis
6. use strings and cross references to find custom code

### exfiltration: Step 1 - Confirm The File Is An ESP32 Flash Dump

Start with basic file inspection, but do not trust file too much on embedded firmware. Useful output The DOS result is a false lead. ESP32 images commonly start with 0xe9, which can confuse generic file detection. The 8 MiB size and ESP-style headers are consistent with a raw flash dump. This particular ESP32-S3 Arduino image has a bootloader image at 0x0, the partition table at 0x8000, and NVS at 0x9000. Check the partition table manually. Useful excerpt The table describes the useful regions b

```bash
wc -c firmware.bin
file firmware.bin
xxd -g1 -l 0x40 firmware.bin
```

**Expected:** 8388608 firmware.bin
firmware.bin: DOS executable (COM)
00000000: e9 03 02 3f b8 88 3c 40 ee 00 00 00 09 00 00 00  ...?..<@........
00000010: 00 ff ff 00 00 00 00 01 20 28 ce 3f 6c 11 00 00  ........ (.?l...
00000020: 50 00 00 00 01 00 00 00 76 35 2e 35 2e 31 2d 32  P.......v5.5.1-2
00000030: 35 35 2d 67 30 37 65 39 62 66 34 39 37 30 00 00  55-g07e9bf4970..
...
00008000: aa 50 01 02 00 90 00 00 00 50 00 00 6e 76 73 00  .P.......P..nvs.
00008020: aa 50 01 00 00 e0 00 00 00 20 00 00 6f 74 61 64  .P....... ..otad
00008040: aa 50 00 10 00 00 01 00 00 00 33 00 61 70 70 30  .P........3.app0
00008060: aa 50 00 11 00 00 34 00 00 00 33 00 61 70 70 31  .P....4...3.app1
00008080: aa 50 01 82 00 00 67 00 00 00 18 00 73 70 69 66  .P....g.....spif
000080a0: aa 50 01 03 00 00 7f 00 00 00 01 00 63 6f 72 65  .P..........core
000080c0: eb eb ff ff ff ff ff ff ff ff ff ff ff ff ff ff  ................
...
name      type/subtype   offset     size
nvs       data/0x02      0x009000   0x005000
otadata   data/0x00      0x00e000   0x002000
app0      app/ota_0      0x010000   0x330000
app1      app/ota_1      0x340000   0x330000
spiffs    data/spiffs    0x670000   0x180000
coredump  data/coredump  0x7f0000

### exfiltration: Step 1 - Confirm The File Is An ESP32 Flash Dump (command 2)

Start with basic file inspection, but do not trust file too much on embedded firmware. Useful output The DOS result is a false lead. ESP32 images commonly start with 0xe9, which can confuse generic file detection. The 8 MiB size and ESP-style headers are consistent with a raw flash dump. This particular ESP32-S3 Arduino image has a bootloader image at 0x0, the partition table at 0x8000, and NVS at 0x9000. Check the partition table manually. Useful excerpt The table describes the useful regions b

```bash
xxd -g1 -s 0x8000 -l 0x1000 firmware.bin
```

**Expected:** 8388608 firmware.bin
firmware.bin: DOS executable (COM)
00000000: e9 03 02 3f b8 88 3c 40 ee 00 00 00 09 00 00 00  ...?..<@........
00000010: 00 ff ff 00 00 00 00 01 20 28 ce 3f 6c 11 00 00  ........ (.?l...
00000020: 50 00 00 00 01 00 00 00 76 35 2e 35 2e 31 2d 32  P.......v5.5.1-2
00000030: 35 35 2d 67 30 37 65 39 62 66 34 39 37 30 00 00  55-g07e9bf4970..
...
00008000: aa 50 01 02 00 90 00 00 00 50 00 00 6e 76 73 00  .P.......P..nvs.
00008020: aa 50 01 00 00 e0 00 00 00 20 00 00 6f 74 61 64  .P....... ..otad
00008040: aa 50 00 10 00 00 01 00 00 00 33 00 61 70 70 30  .P........3.app0
00008060: aa 50 00 11 00 00 34 00 00 00 33 00 61 70 70 31  .P....4...3.app1
00008080: aa 50 01 82 00 00 67 00 00 00 18 00 73 70 69 66  .P....g.....spif
000080a0: aa 50 01 03 00 00 7f 00 00 00 01 00 63 6f 72 65  .P..........core
000080c0: eb eb ff ff ff ff ff ff ff ff ff ff ff ff ff ff  ................
...
name      type/subtype   offset     size
nvs       data/0x02      0x009000   0x005000
otadata   data/0x00      0x00e000   0x002000
app0      app/ota_0      0x010000   0x330000
app1      app/ota_1      0x340000   0x330000
spiffs    data/spiffs    0x670000   0x180000
coredump  data/coredump  0x7f0000

### exfiltration: Step 1 - Confirm The File Is An ESP32 Flash Dump (command 3)

Start with basic file inspection, but do not trust file too much on embedded firmware. Useful output The DOS result is a false lead. ESP32 images commonly start with 0xe9, which can confuse generic file detection. The 8 MiB size and ESP-style headers are consistent with a raw flash dump. This particular ESP32-S3 Arduino image has a bootloader image at 0x0, the partition table at 0x8000, and NVS at 0x9000. Check the partition table manually. Useful excerpt The table describes the useful regions b

```bash
dd if=firmware.bin of=/tmp/bootloader.bin bs=1 count=$((0x8000)) status=none
esptool --chip esp32s3 image-info /tmp/bootloader.bin
```

**Expected:** 8388608 firmware.bin
firmware.bin: DOS executable (COM)
00000000: e9 03 02 3f b8 88 3c 40 ee 00 00 00 09 00 00 00  ...?..<@........
00000010: 00 ff ff 00 00 00 00 01 20 28 ce 3f 6c 11 00 00  ........ (.?l...
00000020: 50 00 00 00 01 00 00 00 76 35 2e 35 2e 31 2d 32  P.......v5.5.1-2
00000030: 35 35 2d 67 30 37 65 39 62 66 34 39 37 30 00 00  55-g07e9bf4970..
...
00008000: aa 50 01 02 00 90 00 00 00 50 00 00 6e 76 73 00  .P.......P..nvs.
00008020: aa 50 01 00 00 e0 00 00 00 20 00 00 6f 74 61 64  .P....... ..otad
00008040: aa 50 00 10 00 00 01 00 00 00 33 00 61 70 70 30  .P........3.app0
00008060: aa 50 00 11 00 00 34 00 00 00 33 00 61 70 70 31  .P....4...3.app1
00008080: aa 50 01 82 00 00 67 00 00 00 18 00 73 70 69 66  .P....g.....spif
000080a0: aa 50 01 03 00 00 7f 00 00 00 01 00 63 6f 72 65  .P..........core
000080c0: eb eb ff ff ff ff ff ff ff ff ff ff ff ff ff ff  ................
...
name      type/subtype   offset     size
nvs       data/0x02      0x009000   0x005000
otadata   data/0x00      0x00e000   0x002000
app0      app/ota_0      0x010000   0x330000
app1      app/ota_1      0x340000   0x330000
spiffs    data/spiffs    0x670000   0x180000
coredump  data/coredump  0x7f0000

### exfiltration: Step 2 - Extract The Application Partition

Carve out app0 from the full flash dump. Use esptool to inspect the ESP32-S3 image header. Useful excerpt The two regions to focus on first are shown below. DRAM is also useful later for resolving initialized global pointers. Carve those two regions so they can be loaded cleanly in Ghidra. There is a small trap here. The File offs value points at the 8-byte ESP segment header. The bytes that should be mapped at Load addr start immediately after that header, so the payload offsets are 0x18 + 8 =

```bash
dd if=firmware.bin of=/tmp/app0.bin bs=1 skip=$((0x10000)) count=$((0x330000)) status=none
```

**Expected:** ESP32S3 Image Header
====================
Entry point: 0x40375cd8
Segments: 6
Flash size: 8MB
Flash freq: 80m
Flash mode: DIO

Segments Information
====================
Segment   Length   Load addr   File offs  Memory types
-------  -------  ----------  ----------  ------------
      0  0x22d40  0x3c0a0020  0x00000018  DROM
      1  0x05248  0x3fc96c00  0x00022d60  BYTE_ACCESSIBLE, MEM_INTERNAL, DRAM
      2  0x08060  0x40374000  0x00027fb0  MEM_INTERNAL, IRAM
      3  0x9a404  0x42000020  0x00030018  IROM
      4  0x0aae4  0x4037c060  0x000ca424  MEM_INTERNAL, IRAM
      5  0x00020  0x50000200  0x000d4f10  RTC_DATA
...
DROM: strings, constants, and read-only data at 0x3c0a0020
IROM: flash-mapped code at 0x42000020
...
DRAM: writable globals at 0x3fc96c00

### exfiltration: Step 2 - Extract The Application Partition (command 2)

Carve out app0 from the full flash dump. Use esptool to inspect the ESP32-S3 image header. Useful excerpt The two regions to focus on first are shown below. DRAM is also useful later for resolving initialized global pointers. Carve those two regions so they can be loaded cleanly in Ghidra. There is a small trap here. The File offs value points at the 8-byte ESP segment header. The bytes that should be mapped at Load addr start immediately after that header, so the payload offsets are 0x18 + 8 =

```bash
esptool --chip esp32s3 image-info /tmp/app0.bin
```

**Expected:** ESP32S3 Image Header
====================
Entry point: 0x40375cd8
Segments: 6
Flash size: 8MB
Flash freq: 80m
Flash mode: DIO

Segments Information
====================
Segment   Length   Load addr   File offs  Memory types
-------  -------  ----------  ----------  ------------
      0  0x22d40  0x3c0a0020  0x00000018  DROM
      1  0x05248  0x3fc96c00  0x00022d60  BYTE_ACCESSIBLE, MEM_INTERNAL, DRAM
      2  0x08060  0x40374000  0x00027fb0  MEM_INTERNAL, IRAM
      3  0x9a404  0x42000020  0x00030018  IROM
      4  0x0aae4  0x4037c060  0x000ca424  MEM_INTERNAL, IRAM
      5  0x00020  0x50000200  0x000d4f10  RTC_DATA
...
DROM: strings, constants, and read-only data at 0x3c0a0020
IROM: flash-mapped code at 0x42000020
...
DRAM: writable globals at 0x3fc96c00

### exfiltration: Step 2 - Extract The Application Partition (command 3)

Carve out app0 from the full flash dump. Use esptool to inspect the ESP32-S3 image header. Useful excerpt The two regions to focus on first are shown below. DRAM is also useful later for resolving initialized global pointers. Carve those two regions so they can be loaded cleanly in Ghidra. There is a small trap here. The File offs value points at the 8-byte ESP segment header. The bytes that should be mapped at Load addr start immediately after that header, so the payload offsets are 0x18 + 8 =

```bash
dd if=/tmp/app0.bin of=/tmp/drom.bin bs=1 skip=$((0x20)) count=$((0x22d40)) status=none
dd if=/tmp/app0.bin of=/tmp/irom.bin bs=1 skip=$((0x30020)) count=$((0x9a404)) status=none
dd if=/tmp/app0.bin of=/tmp/dram.bin bs=1 skip=$((0x22d68)) count=$((0x05248)) status=none
```

**Expected:** ESP32S3 Image Header
====================
Entry point: 0x40375cd8
Segments: 6
Flash size: 8MB
Flash freq: 80m
Flash mode: DIO

Segments Information
====================
Segment   Length   Load addr   File offs  Memory types
-------  -------  ----------  ----------  ------------
      0  0x22d40  0x3c0a0020  0x00000018  DROM
      1  0x05248  0x3fc96c00  0x00022d60  BYTE_ACCESSIBLE, MEM_INTERNAL, DRAM
      2  0x08060  0x40374000  0x00027fb0  MEM_INTERNAL, IRAM
      3  0x9a404  0x42000020  0x00030018  IROM
      4  0x0aae4  0x4037c060  0x000ca424  MEM_INTERNAL, IRAM
      5  0x00020  0x50000200  0x000d4f10  RTC_DATA
...
DROM: strings, constants, and read-only data at 0x3c0a0020
IROM: flash-mapped code at 0x42000020
...
DRAM: writable globals at 0x3fc96c00

### analysis: Step 3 - Set Up Ghidra Manually

Open Ghidra and create a project for the firmware. Import /tmp/irom.bin as a raw binary. If the Xtensa language is not available in your Ghidra installation, install an Xtensa processor module first and restart Ghidra. Do not import the full flash dump as a single flat executable. The code and data are mapped at ESP32 virtual addresses, so a flat import will make cross references harder to reason about. During import, keep these options in mind. After importing IROM, open the Memory Map and add

**Expected:** Language: Xtensa / little endian / 32-bit
Base address: 0x42000020
...
Format        Raw Binary
Language      Xtensa little-endian
Base address  same as the IROM load address
Analyzer      enable default analysis after import
...
Block name: DROM
File:       /tmp/drom.bin
Address:    0x3c0a0020
Length:     0x22d40
Permissions: read
...
Block name: DRAM
File:       /tmp/dram.bin
Address:    0x3fc96c00
Length:     0x5248
Permissions: read/write
...
1. open the Symbol Tree and confirm functions exist near 0x42000020
2. open Window -> Memory Map and confirm IROM, DROM, and DRAM have different bases
3. press G and jump to 0x3c0a0020 and confirm it lands in DROM
4. press G and jump to 0x3fc96c00 and confirm it shows initialized global data
5. press G and jump to 0x42000020 and confirm it lands in executable code/data

### analysis: Step 4 - Use Strings As Anchors

Before browsing code, inspect strings in the extracted app. Relevant hits from the output These offsets are app-file offsets. The strings are in the DROM segment, whose file bytes start at app offset 0x20 and load at 0x3c0a0020. Convert them as shown below. In Ghidra, go to those DROM addresses and create strings if auto-analysis did not already do it. The Wi-Fi strings confirm that we are in the Arduino sketch data, while blink_task is the cleanest direct anchor into the custom setup routine. M

```bash
strings -a -n 4 -t x /tmp/app0.bin | head -n 80
strings -a -n 4 -t x /tmp/app0.bin | grep -Ei 'ssid|pass|blink|spy|bug|task'
```

**Expected:** 00000120 blink_task
0000012b bugged26
00000134 SpyHouse
...
blink_task -> 0x3c0a0120
bugged26   -> 0x3c0a012b
SpyHouse   -> 0x3c0a0134
...
1. press G and jump to 0x3c0a0120
2. if the bytes are not typed as a string, select them and press A or use Data -> TerminatedCString
3. right-click the string and choose References -> Show References to Address
4. follow the code reference into IROM
5. keep the Wi-Fi strings nearby as context while reading the setup code
...
s_blink_task     at 0x3c0a0120 -> blink_task
s_wifi_password  at 0x3c0a012b -> bugged26
s_wifi_ssid      at 0x3c0a0134 -> SpyHouse
encrypted_flag   at 0x3c0b103b -> 10 a0 68 e7 5d e6 e7 0f 12 bb b2 f3 ca b4 d2 02 cb de d8 20 0d e5 68 92 42 00 be 14 f0 7b ba 01

## Source

- Repository: `hackthebox/cyber-apocalypse-ctf-2026`
- Path: `hardware/Wireless Connections/README.md`
- Commit: `9f0a3510866870cff3447ad1a21645c1c911d753`
- URL: https://github.com/hackthebox/cyber-apocalypse-ctf-2026/blob/9f0a3510866870cff3447ad1a21645c1c911d753/hardware/Wireless%20Connections/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
