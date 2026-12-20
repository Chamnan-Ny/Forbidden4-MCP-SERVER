# Titan Relay — CTF Write-up

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-3A4DE9A914859FA5`
> Repository: ushoxa/HI-Cyber-Con-2026-CTF
> Original path: Binary Exploitation/Titan Relay/Titan Relay.md
> Source: https://github.com/ushoxa/HI-Cyber-Con-2026-CTF/blob/5a244e972dd80965ae1d786de3661c334351a04e/Binary%20Exploitation/Titan%20Relay/Titan%20Relay.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `buffer_overflow`
**Platform:** HI Cyber Con 2026
**Difficulty:** 

## Description

A relay console is open to operators. Recover the flag. We were given a ZIP archive containing a Windows executable, Docker configuration files, and a local testing flag. The remote service exposed a simple interface: Our objective was to exploit the custom virtual machine implemented inside the executable and recover the real flag from the remote server.

## Concept

After extracting the archive, I found the main binary: titan_relay.exe The Docker configuration showed that the binary was executed using Wine and that the flag was stored at /flag.txt. Since the program was a Windows executable, the path could also be accessed through Wine as: Z:\flag.txt The console accepted a hexadecimal capsule containing encoded VM instructions. Reverse engineering revealed that the program decoded these instructions and executed them inside a custom register-based virtual machine. The VM exposed instructions for arithmetic, memory operations, and a privileged dispatch routine.

## Objective

Reproduce the documented solution for Titan Relay — CTF Write-up and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 1. Challenge Description
- Vulnerability 1: Information Disclosure
- Vulnerability 2: Out-of-Bounds Memory Write
- Step 3: Construct the argument structure

## Tools

python, file, docker

## Phases

### analysis: 1. Challenge Description

A relay console is open to operators. Recover the flag. We were given a ZIP archive containing a Windows executable, Docker configuration files, and a local testing flag. The remote service exposed a simple interface: Our objective was to exploit the custom virtual machine implemented inside the executable and recover the real flag from the remote server.

Documented artifact:
=== TITAN RELAY :: route consensus vm ===
1) load capsule
2) quit
Option >

### analysis: Vulnerability 1: Information Disclosure

Opcode 0x71 provided access to internal values when supplied with a trusted pointer. By first reading the trusted pointer with 0x21, we could retrieve three guarded values: The lower 32 bits of a secret key. The upper 32 bits of the secret key. The secret key XORed with the protected callback address. This allowed us to reconstruct both the full 64-bit key and the callback address. Conceptually: These values were necessary to satisfy the privileged handler's validation checks.

Documented artifact:
key = low | (high << 32)
callback = leaked_value ^ key

### analysis: Vulnerability 2: Out-of-Bounds Memory Write

Opcode 0x32 performed a 32-bit memory write using a signed index. The memory address was calculated as: The critical problem was that negative indices were accepted. By supplying indices such as -10 and -9, we could write before the intended VM scratchpad region. This gave us access to protected state that ordinary capsule instructions should not have been able to modify.

Documented artifact:
address = base + 0x58 + index * 8 + lane * 4

### analysis: Step 3: Construct the argument structure

The privileged handler expected a structure containing a valid key, encrypted path pointer, checksums, and path length. The reconstructed layout was: The checksums were calculated from the 64-bit key: The length field was set to 11, matching Z:\flag.txt without the null terminator. Getting the second checksum correct was essential. An earlier payload used low + high, which caused the server to reject the order.

Documented artifact:
+0x00  uint64  secret_key
+0x08  uint64  encrypted_path_pointer
+0x10  uint32  checksum_1
+0x14  uint32  path_length
+0x18  uint32  checksum_2

### analysis: Step 3: Construct the argument structure (command 2)

The privileged handler expected a structure containing a valid key, encrypted path pointer, checksums, and path length. The reconstructed layout was: The checksums were calculated from the 64-bit key: The length field was set to 11, matching Z:\flag.txt without the null terminator. Getting the second checksum correct was essential. An earlier payload used low + high, which caused the server to reject the order.

Documented artifact:
low  = key & 0xffffffff
high = key >> 32

checksum_1 = low ^ high
checksum_2 = (checksum_1 + low) & 0xffffffff

### flag_recovery: Step 4: Encrypt the flag path

The handler expected the filename to be XOR-encrypted using bytes of the secret key. We constructed the target path: Each byte was encrypted using: The encrypted path, including its null terminator, was placed at memory offset 0xB0.

Documented artifact:
cipher[i] = path[i] ^ ((key >> (8 * (i % 8))) & 0xff)

**Expected:** Z:\flag.txt

### analysis: 5. Payload Encoding and Execution

The program did not accept raw VM instructions directly. Each instruction byte was transformed using the following encoding: We wrote a Python script that assembled the VM instructions, encoded the resulting capsule, and submitted it to the remote service over SSL. The final corrected payload contained 47 instructions and 189 bytes. The exploit was executed with: Before the final correction, the server responded: This confirmed that the VM accepted our instruction encoding, but the privileged ha

Documented artifact:
encoded[i] = raw[i] ^ ((0x71 + 0x3d * i) & 0xff)

**Expected:** [+] capsule accepted
[!] order rejected

### analysis: 5. Payload Encoding and Execution (command 2)

The program did not accept raw VM instructions directly. Each instruction byte was transformed using the following encoding: We wrote a Python script that assembled the VM instructions, encoded the resulting capsule, and submitted it to the remote service over SSL. The final corrected payload contained 47 instructions and 189 bytes. The exploit was executed with: Before the final correction, the server responded: This confirmed that the VM accepted our instruction encoding, but the privileged ha

```bash
python3 titan-relay-solve.py \
  --host titan-relay-605b860ac75e.chall.hiddeninvestigations.net
```

**Expected:** [+] capsule accepted
[!] order rejected

## Source

- Repository: `ushoxa/HI-Cyber-Con-2026-CTF`
- Path: `Binary Exploitation/Titan Relay/Titan Relay.md`
- Commit: `5a244e972dd80965ae1d786de3661c334351a04e`
- URL: https://github.com/ushoxa/HI-Cyber-Con-2026-CTF/blob/5a244e972dd80965ae1d786de3661c334351a04e/Binary%20Exploitation/Titan%20Relay/Titan%20Relay.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
