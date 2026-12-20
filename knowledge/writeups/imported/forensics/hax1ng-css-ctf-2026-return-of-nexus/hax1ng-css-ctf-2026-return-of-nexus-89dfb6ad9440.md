# Ghost Frequency

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-9A7BD1586EF7D762`
> Repository: hax1ng/css-ctf-2026-return-of-nexus
> Original path: forensics/ghost-frequency/README.md
> Source: https://github.com/hax1ng/css-ctf-2026-return-of-nexus/blob/7cbcbb44022c3743af5d20968d431f7a55caf583/forensics/ghost-frequency/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** Css CTF 2026 Return Of Nexus
**Difficulty:** 

## Description

KBR-17's maintenance black box survived The Severance, but its final transmission never reached the Nexus archive. Relay documentation says the recorder captured two channels simultaneously: one carried visual diagnostics, the other low-rate packet telemetry. Reconstruct the final transmission from both — beware of stale retried data. Attachment: KBR17_blackbox.wav (stereo 48 kHz/16-bit, 115.2 s — 22 MiB, omitted here, see Files).

## Concept

Reproduce the documented solution for Ghost Frequency and recover the flag.

## Objective

Reproduce the documented solution for Ghost Frequency and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 3/3 snippets parsed; none executed.

## Indicators

- Vulnerability / core concept
- Exploitation
- Exploitation (command 2)
- Exploitation (command 3)

## Tools

python

## Phases

### analysis: Vulnerability / core concept

Two-channel demodulation + parity recovery + stale-retry rejection. The transmission is a GZIP archive split into eight 1024-byte DATA blocks D0..D7, sent over the FSK channel, with redundancy so it can be rebuilt even though two blocks are missing and one block arrives as a stale duplicate: The SSTV image is the control sheet: it prints the session (NX-771), the FSK parameters, the block layout, the two XOR parity groups, and — critically — the authoritative CRC32 of every block. The FSK channe

Documented artifact:
PARITY_A = D0 ^ D1 ^ D2 ^ D3     ->  recovers missing D2
PARITY_B = D4 ^ D5 ^ D6 ^ D7     ->  recovers missing D5

### exploitation: Exploitation

1. Decode the SSTV control sheet. decode_sstv.py FM-demodulates the left channel (Hilbert transform → instantaneous frequency), samples Martin M1 timing, and renders the frame. It yields: session NX-771; Bell 202 / 1200 / 8N1; DATA = base64, 1024-byte blocks; 5757-byte GZIP archive; parity groups A/B; and the authoritative CRC32 for D0..D7. 2. Demodulate the telemetry channel losslessly: This gives ten NXPKT|... lines (committed as telemetry_raw.txt). Each packet base64-decodes to its advertised

```bash
minimodem --rx -f channel1.wav -q 1200 > telemetry_raw.txt
```

### exploitation: Exploitation (command 2)

1. Decode the SSTV control sheet. decode_sstv.py FM-demodulates the left channel (Hilbert transform → instantaneous frequency), samples Martin M1 timing, and renders the frame. It yields: session NX-771; Bell 202 / 1200 / 8N1; DATA = base64, 1024-byte blocks; 5757-byte GZIP archive; parity groups A/B; and the authoritative CRC32 for D0..D7. 2. Demodulate the telemetry channel losslessly: This gives ten NXPKT|... lines (committed as telemetry_raw.txt). Each packet base64-decodes to its advertised

```python
expected = {0:0xA66FEFC8, 1:0x7C3DCD2A, 2:0x1812F5CD, 3:0xBB1810C0,
            4:0xD6CCE79E, 5:0x6B9F6550, 6:0x2A18C562, 7:0x3D924BBF}
# D6 retry 1 (C04CF7F5) passes WIRECRC but is STALE -> rejected
# D6 retry 2 (2A18C562) matches the SSTV CRC -> used
recovered = bytes(a^b^c^d for a,b,c,d in zip(parity['A'], D0, D1, D3))  # -> D2
```

### exploitation: Exploitation (command 3)

1. Decode the SSTV control sheet. decode_sstv.py FM-demodulates the left channel (Hilbert transform → instantaneous frequency), samples Martin M1 timing, and renders the frame. It yields: session NX-771; Bell 202 / 1200 / 8N1; DATA = base64, 1024-byte blocks; 5757-byte GZIP archive; parity groups A/B; and the authoritative CRC32 for D0..D7. 2. Demodulate the telemetry channel losslessly: This gives ten NXPKT|... lines (committed as telemetry_raw.txt). Each packet base64-decodes to its advertised

```bash
python3 reassemble.py
recovered 2 0X1812F5CD expected 0X1812F5CD
recovered 5 0X6B9F6550 expected 0X6B9F6550
original magic: 00000800000000000203
content bytes 10240 prefix b'NX-771/final_message.txt...'
```

### flag_recovery: Flag

Perform the documented Flag step.

Documented artifact:
<REDACTED_FLAG>

## Lessons Learned

- A multi-channel recording can hide an out-of-band "control sheet" — here the SSTV image
- Per-packet wire CRCs only prove a packet arrived intact, not that it is the *current* data;
- XOR parity (P = D_a ^ D_b ^ D_c ^ D_d) recovers exactly one missing member per group — pair

## Source

- Repository: `hax1ng/css-ctf-2026-return-of-nexus`
- Path: `forensics/ghost-frequency/README.md`
- Commit: `7cbcbb44022c3743af5d20968d431f7a55caf583`
- URL: https://github.com/hax1ng/css-ctf-2026-return-of-nexus/blob/7cbcbb44022c3743af5d20968d431f7a55caf583/forensics/ghost-frequency/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
