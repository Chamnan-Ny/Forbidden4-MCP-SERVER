# hiCTF — Operation Chimera (Forensics / Network)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-96B3278668EA504D`
> Repository: ushoxa/HI-Cyber-Con-2026-CTF
> Original path: network/Operation Chimera/Operation Chimera.md
> Source: https://github.com/ushoxa/HI-Cyber-Con-2026-CTF/blob/5a244e972dd80965ae1d786de3661c334351a04e/network/Operation%20Chimera/Operation%20Chimera.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `network_forensics`
**Platform:** HI Cyber Con 2026 CTF
**Difficulty:** 

## Description

1. A workstation leaks a file over DNS. 136 queries for sync-NNN.telemetry.corp.internal each carry 266 bytes in a custom EDNS0 option starting with CHIM, and they're sent in shuffled order. 2. Each chunk is [nonce 2][CRC16 2] ‖ Enc(seq 2 ‖ data 256). 31 chunks share CRC 0x41e8, which is the CRC-16/CCITT-FALSE of 256 zero bytes. Those chunks are encrypted zeros, so their ciphertext is the raw keystream (known plaintext for free). 3. The keystream is HMAC-SHA256(K, nonce ‖ counter). K is the ServerHello random from a fake TLS handshake with delta.corp.internal, which the SOC alert points at. 4. Decrypting and reordering the chunks gives a stripped x86-64 ELF that checks a flag. Its check is i

## Concept

1. A workstation leaks a file over DNS. 136 queries for sync-NNN.telemetry.corp.internal each carry 266 bytes in a custom EDNS0 option starting with CHIM, and they're sent in shuffled order. 2. Each chunk is [nonce 2][CRC16 2] ‖ Enc(seq 2 ‖ data 256). 31 chunks share CRC 0x41e8, which is the CRC-16/CCITT-FALSE of 256 zero bytes. Those chunks are encrypted zeros, so their ciphertext is the raw keystream (known plaintext for free). 3. The keystream is HMAC-SHA256(K, nonce ‖ counter). K is the ServerHello random from a fake TLS handshake with delta.corp.internal, which the SOC alert points at. 4. Decrypting and reordering the chunks gives a stripped x86-64 ELF that checks a flag. Its check is i

## Objective

Reproduce the documented solution for hiCTF — Operation Chimera (Forensics / Network) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 1. Triage
- 1. Triage (command 2)
- 2. The DNS tunnel
- 2. The DNS tunnel (command 2)

## Tools

ffuf, sqlmap, python, strings, file, tshark, git

## Phases

### analysis: 1. Triage

The archive holds one file, operation_chimera.pcap: 159k packets, 238 MB, 26 seconds. Everything comes from one host, {target_ip} (dev-ws-davis, a DevSecOps workstation according to the alert). Most of the traffic is noise: The alert served over HTTP explains the setup: So the plan is: the DNS burst is the exfiltration and the TLS session holds the key.

```bash
tshark -r operation_chimera.pcap -q -z io,phs
tshark -r operation_chimera.pcap -q -z conv,ip
```

### analysis: 1. Triage (command 2)

The archive holds one file, operation_chimera.pcap: 159k packets, 238 MB, 26 seconds. Everything comes from one host, {target_ip} (dev-ws-davis, a DevSecOps workstation according to the alert). Most of the traffic is noise: The alert served over HTTP explains the setup: So the plan is: the DNS burst is the exfiltration and the TLS session holds the key.

Documented artifact:
"event_type": "HIGH_FREQUENCY_DNS_TUNNEL_SUSPECT",
"source_ip": "{target_ip}", "destination_ip": "{target_ip}",
"notes": "NetFlow collector also noted a prior brief TCP/443 connection from the same host
          to infrastructure node delta.corp.internal ({target_ip}). ..."

### analysis: 2. The DNS tunnel

The tunnel queries are 270-byte UDP packets. The data is in the OPT record: What I saw: 135 payloads are 262 bytes after CHIM and one is 134 bytes. The short one, the obvious last chunk, is at capture index 55, so the chunks were sent shuffled. The qname numbers, source ports and timing don't give the order. Five qnames repeat with different payloads. The payload bytes look uniformly random, except that bytes 2–3 equal 41 e8 in 31 of the 136 chunks.

Documented artifact:
0060  00 00 29 10 00 00 00 80 00 01 0e fd e9 01 0a 43 48 49 4d bc   ..)............CHIM.
      │  │     │     │           │     │     │     └ "CHIM" + 262 bytes
      │  │     │     │           │     │     └ option length 0x010a = 266
      │  │     │     │           │     └ option code 0xfde9 = 65001 (private use)
      │  │     │     │           └ RDLEN 270
      │  │     │     └ ext-RCODE/ver/DO
      │  │     └ UDP size 4096
      │  └ TYPE OPT
      └ root

### analysis: 2. The DNS tunnel (command 2)

The tunnel queries are 270-byte UDP packets. The data is in the OPT record: What I saw: 135 payloads are 262 bytes after CHIM and one is 134 bytes. The short one, the obvious last chunk, is at capture index 55, so the chunks were sent shuffled. The qname numbers, source ports and timing don't give the order. Five qnames repeat with different payloads. The payload bytes look uniformly random, except that bytes 2–3 equal 41 e8 in 31 of the 136 chunks.

```bash
tshark -r operation_chimera.pcap -Y 'dns.qry.name contains "telemetry"' \
       -T fields -e frame.number -e udp.srcport -e dns.qry.name -e udp.payload > dns.tsv
```

### analysis: The `41e8` trick

If a field had the same ciphertext under 31 different keystreams, that would be suspicious. A cleartext field taking the same value is easy to explain. Sizes suggested 262 = 6 + 256 and 134 = 6 + 128, so I checked whether 0x41e8 is a common checksum of a constant 256-byte block: It matches exactly. Bytes 2–3 are the CRC-16/CCITT-FALSE of the plaintext data, sent in the clear. The 31 matching chunks are blocks of zeros from the exfiltrated file (padding inside an ELF), so their ciphertext is the

```python
>>> crc16_ccitt_false(b"\x00" * 256)   # poly 0x1021, init 0xFFFF, no reflection, xorout 0
0x41e8
```

### exploitation: 3. Recovering the cipher

Since I had pure keystream, I could test generator guesses directly: Plain LFSR? Berlekamp–Massey on a zero chunk gives linear complexity ≈1024 out of 2048 bits. Running BM separately on each bit position of the bytes also gives the maximum. So it isn't any LFSR or other GF(2)-linear generator, and not a CSS-style add-with-carry combiner (whose low bit would stay linear). The khanacademy "Modular Arithmetic & LFSR Sequences" response was a lure here. The LFSR shows up later, in the binary. No ov

Documented artifact:
HMAC HIT sha256  key=ServerHello.random  msg=nonce(2) ‖ ctr=0x0001  -> found at payload offset 36

**Expected:** 3c891e45aad02f81b7649e125088da7c913247f008c3296b8a714e5d2319bb04
...
exfil.bin: ELF 64-bit LSB pie executable, x86-64, static-pie linked, stripped

### exploitation: 3. Recovering the cipher (command 2)

Since I had pure keystream, I could test generator guesses directly: Plain LFSR? Berlekamp–Massey on a zero chunk gives linear complexity ≈1024 out of 2048 bits. Running BM separately on each bit position of the bytes also gives the maximum. So it isn't any LFSR or other GF(2)-linear generator, and not a CSS-style add-with-carry combiner (whose low bit would stay linear). The khanacademy "Modular Arithmetic & LFSR Sequences" response was a lure here. The LFSR shows up later, in the binary. No ov

Documented artifact:
offset  0      2        4       6                                 262
        ┌──────┬────────┬───────┬──────────────────────────────────┐
        │nonce │ CRC16  │  seq  │           data (256)             │
        └──────┴────────┴───────┴──────────────────────────────────┘
          clear   clear  └────── XOR keystream ───────────────────┘
keystream = HMAC-SHA256(ServerRandom, nonce‖0x0000) ‖ HMAC(…, nonce‖0x0001) ‖ …
CRC16 = CRC-16/CCITT-FALSE(data)

**Expected:** 3c891e45aad02f81b7649e125088da7c913247f008c3296b8a714e5d2319bb04
...
exfil.bin: ELF 64-bit LSB pie executable, x86-64, static-pie linked, stripped

### analysis: 4. Reversing the payload

I analyzed the binary statically only and never ran it. strings shows a banner (OPERATION CHIMERA // HARDWARE SECURITY ENCLAVE), the fake flag again under "Hardware trace probe detected… Key Token:", and Usage: %s . main (at 0x1090): 1. Calls ptrace(PTRACE_TRACEME). If it fails (debugger attached), it prints the "trace probe" message with the decoy flag and exits. 2. Requires strlen(argv[1]) == 0x2b (43), strncmp(argv[1], "<REDACTED_FLAG>'. 3. Calls the checker at 0x1580 a

```asm
1581  movzx ecx, byte [0x9008]      ; state = 0xa5   (.data, file offset 0x8008)
158d  mov   edi, 13                 ; add constant
1598  mov   esi, 0x5c               ; chain byte
159d  lea   r10, [0x6280]           ; S-box (a permutation)
15a4  lea   r9,  [0x6240]           ; 43-byte target
15b0  lea   eax, [rcx+rcx]          ; state <<= 1
15b5  xor   ebx, 0x1d               ;   ^ 0x1d if the top bit was set   (GF(2^8) xtime / Galois LFSR)
15bf  xor   al, [r11+rdx]           ; state ^ flag[i]
15c6  movzx ebx, byte [r10+rax]     ; sbox[...]
15cb  add   ebx, edi                ; + (13 + 7i)
15cf  rol   al, 3
15d2  xor   eax, esi                ; ^ previous target byte
15d9  cmp   sil, al                 ; == target[i] ?
15e3  add   edi, 7
```

**Expected:** shows a banner (OPERATION CHIMERA // HARDWARE SECURITY ENCLAVE), the fake flag again under "Hardware trace probe detected… Key Token:", and Usage: %s .

**Fallback:** If it fails (debugger attached), it prints the "trace probe" message with the decoy flag and exits.

### analysis: 4. Reversing the payload (command 2)

I analyzed the binary statically only and never ran it. strings shows a banner (OPERATION CHIMERA // HARDWARE SECURITY ENCLAVE), the fake flag again under "Hardware trace probe detected… Key Token:", and Usage: %s . main (at 0x1090): 1. Calls ptrace(PTRACE_TRACEME). If it fails (debugger attached), it prints the "trace probe" message with the decoy flag and exits. 2. Requires strlen(argv[1]) == 0x2b (43), strncmp(argv[1], "<REDACTED_FLAG>'. 3. Calls the checker at 0x1580 a

Documented artifact:
state   = xtime(state)                        # poly 0x11d, starts at 0xa5
target[i] = rol8((sbox[state ^ flag[i]] + 13 + 7i) & 0xff, 3) ^ target[i-1]   # target[-1] = 0x5c

**Expected:** shows a banner (OPERATION CHIMERA // HARDWARE SECURITY ENCLAVE), the fake flag again under "Hardware trace probe detected… Key Token:", and Usage: %s .

**Fallback:** If it fails (debugger attached), it prints the "trace probe" message with the decoy flag and exits.

### analysis: 4. Reversing the payload (command 3)

I analyzed the binary statically only and never ran it. strings shows a banner (OPERATION CHIMERA // HARDWARE SECURITY ENCLAVE), the fake flag again under "Hardware trace probe detected… Key Token:", and Usage: %s . main (at 0x1090): 1. Calls ptrace(PTRACE_TRACEME). If it fails (debugger attached), it prints the "trace probe" message with the decoy flag and exits. 2. Requires strlen(argv[1]) == 0x2b (43), strncmp(argv[1], "<REDACTED_FLAG>'. 3. Calls the checker at 0x1580 a

Documented artifact:
flag[i] = sbox⁻¹[(ror8(target[i] ^ target[i-1], 3) - (13 + 7i)) & 0xff] ^ state_i

**Expected:** shows a banner (OPERATION CHIMERA // HARDWARE SECURITY ENCLAVE), the fake flag again under "Hardware trace probe detected… Key Token:", and Usage: %s .

**Fallback:** If it fails (debugger attached), it prints the "trace probe" message with the decoy flag and exits.

### exploitation: 6. Solver

The script goes from the pcap to the flag in one run. It needs tshark. Note: this combined script merges the two scripts that produced the flag during the solve (decrypt/reassemble and checker inversion). The original challenge files were gone when I wrote this up, so the merged version hasn't been rerun as one piece.

```python
#!/usr/bin/env python3
# Operation Chimera solver: pcap -> decrypted ELF -> flag
# usage: python3 solve_chimera.py operation_chimera.pcap
import hashlib, hmac, subprocess, sys

PCAP = sys.argv[1]
# ServerHello.random from the fake TLS handshake with delta.corp.internal ({target_ip})
KEY = bytes.fromhex("3c891e45aad02f81b7649e125088da7c913247f008c3296b8a714e5d2319bb04")

def crc16_ccitt_false(data):
    crc = 0xFFFF
    for b in data:
        crc ^= b  exfil.bin")

# 2. invert the flag checker at 0x1580
sbox, tgt = elf[0x6280:0x6380], elf[0x6240:0x6240 + 43]
inv = {v: i for i, v in enumerate(sbox)}
state, prev, add, flag = 0xA5, 0x5C, 13, bytearray()
for i in range(43):
    state = ((state > 3) | (x << 5)) & 0xFF           # undo rol 3
    flag.append(inv[(t - add) & 0xFF] ^ state)
    prev, add = tgt[i], add + 7
print("[+] flag:", flag.decode())
```

## Lessons Learned

- Fields that repeat across packets reveal structure. One cleartext CRC turned an unknown cipher into a known-plaintext problem.
- Follow the alert's side note. The "brief TCP/443 connection" was the key exchange. The ServerHello random was the only non-filler value in the handshake.
- Test hints against the data. Berlekamp–Massey ruled out an LFSR tunnel cipher within minutes, so I stopped chasing it.
- The challenge throws a lot at you on purpose: 230 MB of filler, a decompression bomb, Morse audio, and the same fake flag five times. Don't submit the first <REDACTED_FLAG>

## Source

- Repository: `ushoxa/HI-Cyber-Con-2026-CTF`
- Path: `network/Operation Chimera/Operation Chimera.md`
- Commit: `5a244e972dd80965ae1d786de3661c334351a04e`
- URL: https://github.com/ushoxa/HI-Cyber-Con-2026-CTF/blob/5a244e972dd80965ae1d786de3661c334351a04e/network/Operation%20Chimera/Operation%20Chimera.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
