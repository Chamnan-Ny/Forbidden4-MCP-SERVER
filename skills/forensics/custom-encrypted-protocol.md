---
id: gap-forensics-custom-encrypted-protocol
name: Custom encrypted protocol PCAP decryption
description: Reverse a seized client binary's framing, handshake, KDF, rekeying, and keystream to decrypt custom TCP traffic.
category: forensics
triggers: [custom protocol, encrypted pcap, handshake, kdf, radio, binary protocol, session key]
tools: [tshark, tcpdump, objdump, python3]
artifacts: [.pcap, .pcapng, .elf, .exe]
requires: [attachment]
auto: true
trusted: true
priority: 84
network: false
validation: authored
version: 1.0.0
level: advanced
depends_on: [forensics-category-overview, challenge-wireshark-doo-dooo-do-doo-8b38a3]
references: [skill:forensics-category-overview, skill:challenge-wireshark-doo-dooo-do-doo-8b38a3]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
optional_tools: [ghidra]
---
# Custom encrypted protocol PCAP decryption

Use when a PCAP contains a non-standard binary protocol and the challenge supplies the client executable or radio software.

## Steps

### 1. Split and parse both TCP directions

```bash
tshark -r "{attachment}" -q -z conv,tcp -z io,phs
tshark -r "{attachment}" -Y 'tcp.len>0' -T fields -e ip.src -e tcp.srcport -e tcp.seq -e tcp.payload > "{workspace}/payloads.tsv"
```

Reassemble each direction by TCP sequence number. Recover the outer framing: magic bytes, length field and endianness, type/opcode byte, sequence number, ciphertext bytes, and checksum/trailer. If the checksum looks like CRC32 but does not match zlib.crc32, test CRC32C (reflected polynomial `0x82f63b78`).

### 2. Reverse the client's crypto helpers

```bash
file "{attachment}"
strings -a -n 4 "{attachment}" | head -120
objdump -d -M intel "{attachment}" > "{workspace}/client.asm"
grep -nE 'getrandom|clock_gettime|syscall|imul|rol|ror|shr|read@plt|write@plt' "{workspace}/client.asm" | head -160
```

Use Ghidra/headless decompilation for the functions called by the main protocol loop. Identify:
- handshake field layout (random values, timestamp, session ID, version lengths, plaintext handshake type)
- deterministic key-material generator (for example an LCG plus a static XOR mask)
- custom block cipher/KDF rounds, rotation schedules, counter/session/tag words, and feed-forward addition
- handshake session-key derivation (which words are XORed, added, or rekeyed)
- direction-specific message tags and how the per-message sequence/counter indexes 64-byte keystream blocks
- any explicit rekey command before later messages

### 3. Reimplement in Python and validate with known plaintext

```python
import struct

def rol32(x, r):
    r &= 31
    return ((x << r) | (x >> (32 - r))) & 0xffffffff if r else x

# Reimplement the recovered block/KDF function using the exact word order,
# counter/tag placement, and 32-bit masking from the binary.
```

A correct session-key derivation should immediately decrypt a plausible command from the first encrypted record (for example a callsign upload or server greeting). If it does not:
- try both byte orders for length/sequence fields
- verify whether the command byte is encrypted with keystream index 0
- check whether a timestamp/counter is included in the key derivation
- check for a rekey block between commands

### 4. Decrypt all records, follow rekeys, and reassemble files

```python
for frame in frames:
    seq = struct.unpack_from("<I", frame, 1)[0]
    ciphertext = frame[5:]
    plaintext = xor_with_keystream(ciphertext, direction_tag, seq, session_key)
    cmd, data = plaintext[0], plaintext[1:]
    print(seq, hex(cmd), len(data), data[:80])
```

For file-chunk commands, read the embedded offset and copy chunk bytes into a bytearray at that offset. Trim to the size in the final metadata command and verify its CRC/checksum against the reconstructed bytes.

## Expected

Decrypted protocol records with readable commands, a reassembled file matching metadata size/checksum, and the flag or transferred artifact extracted from that file.
