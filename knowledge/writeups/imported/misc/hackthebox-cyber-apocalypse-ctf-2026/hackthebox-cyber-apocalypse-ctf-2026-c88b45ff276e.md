# Synopsis

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-824F15958BACCD81`
> Repository: hackthebox/cyber-apocalypse-ctf-2026
> Original path: hardware/A Fault in the Cinder/README.md
> Source: https://github.com/hackthebox/cyber-apocalypse-ctf-2026/blob/9f0a3510866870cff3447ad1a21645c1c911d753/hardware/A%20Fault%20in%20the%20Cinder/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Cyber Apocalypse CTF 2026
**Difficulty:** 

## Description

A Fault in the Cinder 15th July 2026 Prepared By: TeslaPulse Challenge Author(s): TeslaPulse Difficulty: Hard

## Concept

A Fault in the Cinder 15th July 2026 Prepared By: TeslaPulse Challenge Author(s): TeslaPulse Difficulty: Hard

## Objective

Reproduce the documented solution for Synopsis and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- SPI bus analysis and reconstructing data from a logic-analyzer capture.
- Bounded Cortex-M (Thumb-2) reversing with Ghidra: boot flow, a small crypto/session routine.
- Fault-injection fundamentals: a raw digital trigger and a trigger-relative single instruction skip.
- Basic applied crypto plumbing (SHA-256 / HMAC / ECDSA verification) — used, not broken.

## Tools

python, objdump, file, ghidra, radare2

## Phases

### analysis: Analyzing the handout

The release (hardware_a_fault_in_the_cinder.zip, password hackthebox) contains: Open factory_spi.sr in PulseView. It is the internal SPI bus (SCK/MOSI/MISO/CS_FLASH); the bus master issues flash READ commands (0x03 + 24-bit address) and the flash streams bytes back on MISO. Follow the MISO stream, reassemble bytes by address, and two slot images fall out: production at 0x000000, security counter 5; recovery at 0x040000, security counter 2. Each image begins with a 128-byte CNDR manifest (SHA-256

```python
region = {}
for mosi, miso in spi_transactions:          # per CS-framed SPI transfer
    if not mosi or mosi[0] != 0x03:          # only READ commands carry image bytes
        continue
    addr = int.from_bytes(mosi[1:4], "big")  # 24-bit start address
    for i, b in enumerate(miso[4:]):         # data streams after the 4 command bytes
        region[addr + i] = b
```

**Expected:** show the intended recovery path.

### analysis: The key insight

Load cinder_boot.elf and the reconstructed images into Ghidra. The boot flow validates the manifest, compares the image's security counter against the element's trusted minimum, and — for a recovery image whose counter is too low — runs the ticket path. All of it collapses into a single allowed decision. The enforcement does not stand alone, though: it sits at the end of a short gauntlet of near-identical cmp; beq.n reject gates (secure-element and rollback sanity checks that hold on a genuine b

```asm
; boot_main authorization fold — accumulates `allowed` in r2, then one branch enforces it
; (selected instructions):
0xbe:  cmp    r3, r4     ; counter (r3) >= trusted minimum (r4)   -> counter_ok
0xc6:  cmp    r0, #0     ; ticket status == AUTHORIZED            -> ticket_ok
0xca:  orreq  r2, r2, #1 ; allowed = counter_ok | ticket_ok   (folded into r2)
0xce:  cmp    r2, #0     ; test the accumulated `allowed`
0xd0:  beq.n  reject     ; ENFORCEMENT — skip this, control falls through to launch
```

### analysis: Connecting to the server

The container exposes three interfaces — rig.py speaks all three, at the endpoints your spawned instance provides — each mapping part of the physical bench: Boots are serialized and paced, so blind sweeping is slow; the intended attack derives its one configuration from evidence. These ports are the coffer's own recovery-ward service header — the non-destructive tap the rig clamps onto. The internal SE bus is never reached by opening the shell: the sealing key sits behind an active tamper mesh t

Documented artifact:
delay = D_drv + boot_main = 221 + 26 = 247 cycles

**Expected:** shows the fresh GET_RECOVERY_CHALLENGE, then VERIFY_RECOVERY_TICKET -> AUTH_DENIED, CS_SE rising, and no measurement or unseal traffic.

### flag_recovery: Getting the flag

The recovery application, once booted, opens a factory session and derives a session key from the legacy transport key it carries, the live host/element nonces, and the boot PCR, then unseals the record into a fragmented, tag-authenticated FIFO. Reverse that small routine in the recovered recovery.bin, recover the transport key, replay the derivation on the captured nonces, verify each fragment's tag, unwrap, and reassemble the TLV record — the flag is one of its fields. The routine reversed out

```python
def session_key(k_factory, host_nonce, elem_nonce, boot_pcr):
    return hmac_sha256(k_factory, b"CINDER-SESSION-v1" + host_nonce + elem_nonce + boot_pcr)

def unwrap(k_sess, sid, seq, ct, tag):                                # one FIFO fragment
    assert hmac_sha256(k_sess, pack("<IB", sid, seq) + ct)[:16] == tag       # authenticate
    ks = b"".join(hmac_sha256(k_sess, b"RESPONSE" + pack("<IBI", sid, seq, i))
                  for i in range(-(-len(ct) // 32)))                         # keystream blocks
    return bytes(c ^ k for c, k in zip(ct, ks))                             # XOR to plaintext
```

**Expected:** reveal the order — it proves Cassian authored it.

## Source

- Repository: `hackthebox/cyber-apocalypse-ctf-2026`
- Path: `hardware/A Fault in the Cinder/README.md`
- Commit: `9f0a3510866870cff3447ad1a21645c1c911d753`
- URL: https://github.com/hackthebox/cyber-apocalypse-ctf-2026/blob/9f0a3510866870cff3447ad1a21645c1c911d753/hardware/A%20Fault%20in%20the%20Cinder/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
