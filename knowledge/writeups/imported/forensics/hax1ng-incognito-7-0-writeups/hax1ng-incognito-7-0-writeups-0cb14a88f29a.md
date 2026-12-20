# The Silent Handshake

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-35A24806940B1633`
> Repository: hax1ng/Incognito-7.0-Writeups
> Original path: forensics/The_Silent_Handshake/writeup.md
> Source: https://github.com/hax1ng/Incognito-7.0-Writeups/blob/a5bcd4851cd6ec9cf7ba505d371c786f09d6c92c/forensics/The_Silent_Handshake/writeup.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `network_forensics`
**Platform:** Unknown
**Difficulty:** 

## Description

A 1.3 GB pcap hides a covert channel inside a fake SYN flood: 39 "real" TCP SYN packets (disguised among 10,000 junk flood packets) encode one flag byte each in the low 24 bits of the TCP sequence number, scaled by a secret multiplier recovered from an XOR'd DNS TXT record. The critical gotcha: tshark's default relative sequence number mode silently zeroed out the payload, making it completely invisible until we passed -o tcp.relative_sequence_numbers:false.

## Concept

Reproduce the documented solution for The Silent Handshake and recover the flag.

## Objective

Reproduce the documented solution for The Silent Handshake and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 9/9 snippets parsed; none executed.

## Indicators

- Initial Recon
- Initial Recon (command 2)
- Initial Recon (command 3)
- The Vulnerability / Trick

## Tools

python, file, wireshark, tshark, gmpy2

## Phases

### recon: Initial Recon

First thing: figure out what we're actually dealing with. The output reveals this is a merged capture from two interfaces. Interface 0 is the attack channel (the suspicious traffic), interface 1 is background noise — probably synthetic filler to pad the file and make it look like a real enterprise capture. Let's focus on interface 0. We use tshark (the command-line version of Wireshark) to break down what's in there: Interface 0 has 10,041 packets: 2 DNS packets 10,039 TCP SYNs all headed for 19

```bash
capinfos packet_capture.pcap
```

**Expected:** output reveals this is a merged capture from two interfaces.

### recon: Initial Recon (command 2)

First thing: figure out what we're actually dealing with. The output reveals this is a merged capture from two interfaces. Interface 0 is the attack channel (the suspicious traffic), interface 1 is background noise — probably synthetic filler to pad the file and make it look like a real enterprise capture. Let's focus on interface 0. We use tshark (the command-line version of Wireshark) to break down what's in there: Interface 0 has 10,041 packets: 2 DNS packets 10,039 TCP SYNs all headed for 19

```bash
tshark -r packet_capture.pcap -Y "frame.interface_id==0" -q -z io,phs
```

**Expected:** output reveals this is a merged capture from two interfaces.

### recon: Initial Recon (command 3)

First thing: figure out what we're actually dealing with. The output reveals this is a merged capture from two interfaces. Interface 0 is the attack channel (the suspicious traffic), interface 1 is background noise — probably synthetic filler to pad the file and make it look like a real enterprise capture. Let's focus on interface 0. We use tshark (the command-line version of Wireshark) to break down what's in there: Interface 0 has 10,041 packets: 2 DNS packets 10,039 TCP SYNs all headed for 19

```bash
tshark -r packet_capture.pcap -Y "frame.len==54 and tcp.flags.syn==1" -q | wc -l
# 10000

tshark -r packet_capture.pcap -Y "frame.len==66 and tcp.flags.syn==1" -q | wc -l
# 39
```

**Expected:** output reveals this is a merged capture from two interfaces.

### analysis: The Vulnerability / Trick

There are two nested layers here: Layer 1 — The DNS TXT covert config. The DNS TXT response contains a hex-encoded blob that, when XOR'd with the server IP address as an ASCII string ("{target_ip}"), decodes to a JSON config: XOR with a repeating key is one of the simplest ciphers around — but it works for obfuscation against automated detection, and the hint in the challenge description was pointing straight at it. Layer 2 — TCP sequence number steganography. The 39 real SYN packets each enco

Documented artifact:
tcp_seq = (data_byte * 80211) & 0x00FFFFFF

**Expected:** {"mask": "0x00FFFFFF", "multiplier": 80211, "chk": "0xAA"}

### analysis: The Vulnerability / Trick (command 2)

There are two nested layers here: Layer 1 — The DNS TXT covert config. The DNS TXT response contains a hex-encoded blob that, when XOR'd with the server IP address as an ASCII string ("{target_ip}"), decodes to a JSON config: XOR with a repeating key is one of the simplest ciphers around — but it works for obfuscation against automated detection, and the hint in the challenge description was pointing straight at it. Layer 2 — TCP sequence number steganography. The 39 real SYN packets each enco

Documented artifact:
data_byte = ((tcp_seq & 0x00FFFFFF) * modinv(80211, 2^24)) & 0xFF

**Expected:** {"mask": "0x00FFFFFF", "multiplier": 80211, "chk": "0xAA"}

### exploitation: Step 1: Decode the DNS TXT config

We iterate through each byte of the hex blob and XOR it against the corresponding byte of the key, cycling through the key with i % len(key). Standard Vigenere-style XOR.

```python
txt_hex = "4a1b554f465a0c0b10121e4c05017f7e68737768131c100c59405d4d515e59584b43120a0e0c050308090215134d595b121414170141796f174c"
key = b"{target_ip}"
cfg = bytes(b ^ key[i % len(key)] for i, b in enumerate(bytes.fromhex(txt_hex)))
print(cfg.decode())
# {"mask": "0x00FFFFFF", "multiplier": 80211, "chk": "0xAA"}
```

### exfiltration: Step 2: Extract real SYN sequence numbers — with the critical fix

Here's where we burned about 45 minutes. When we first ran tshark to pull sequence numbers from the 66-byte packets, every single one came back as 0. We thought the seq field was unused. We went on a wild chase through source ports, timing deltas, packet ordering — none of it produced anything readable. Eventually, staring at a hex dump of one of the 66-byte packets: The raw bytes at the TCP sequence number offset were clearly non-zero: things like e3 59 58 ab. But tshark was reporting 0. Why? t

```bash
tshark -r packet_capture.pcap -Y "frame.len==66 and tcp.flags.syn==1" -x | head -40
```

### exfiltration: Step 2: Extract real SYN sequence numbers — with the critical fix (command 2)

Here's where we burned about 45 minutes. When we first ran tshark to pull sequence numbers from the 66-byte packets, every single one came back as 0. We thought the seq field was unused. We went on a wild chase through source ports, timing deltas, packet ordering — none of it produced anything readable. Eventually, staring at a hex dump of one of the 66-byte packets: The raw bytes at the TCP sequence number offset were clearly non-zero: things like e3 59 58 ab. But tshark was reporting 0. Why? t

```bash
tshark -r packet_capture.pcap \
  -o tcp.relative_sequence_numbers:false \
  -Y "ip.dst=={target_ip} and tcp.flags.syn==1 and frame.len==66" \
  -T fields -e tcp.seq
```

### flag_recovery: Step 3: Decode each sequence number to a flag byte

pow(MULT, -1, mod) is Python 3.8's built-in modular inverse — cleaner than importing sympy or gmpy2 for this. We mask off the upper 8 bits (random noise), multiply by the inverse, mask to 8 bits, and we have our byte. Do that for all 39 packets and concatenate. The full solve script is in solve.py.

```python
MULT = 80211
MASK = 0x00FFFFFF

inv = pow(MULT, -1, 1 << 24)  # Python 3.8+ modular inverse
flag = bytes(((s & MASK) * inv) & 0xFF for s in seqs)
print(flag.decode())
```

### analysis: Running It

39 packets, 39 characters, one flag. Clean.

```bash
python3 solve.py
[+] DNS TXT config: {"mask": "0x00FFFFFF", "multiplier": 80211, "chk": "0xAA"}
[+] 39 real SYN packets
[+] Flag:
```

### analysis: Key Takeaways

The big one: always disable relative sequence numbers in tshark when hunting covert channels. This is the lesson the challenge was built around. Relative sequence numbers are great for analyzing normal TCP sessions — they make seq/ack fields human-readable. But they destroy any stego channel that encodes data in the raw sequence number values. The fix is always: Or equivalently in Wireshark: Edit > Preferences > Protocols > TCP > uncheck "Relative sequence numbers". Burn this into muscle memory.

```bash
tshark -o tcp.relative_sequence_numbers:false ...
```

## Lessons Learned

- The big one: always disable relative sequence numbers in tshark when hunting covert channels.
- This is the lesson the challenge was built around.
- Relative sequence numbers are great for analyzing normal TCP sessions — they make seq/ack fields human-readable.
- But they destroy any stego channel that encodes data in the raw sequence number values.
- The fix is always: Or equivalently in Wireshark: Edit > Preferences > Protocols > TCP > uncheck "Relative sequence numbers".
- This challenge combines a config-retrieval layer (DNS TXT) with a data-exfiltration layer (TCP seq).

## Source

- Repository: `hax1ng/Incognito-7.0-Writeups`
- Path: `forensics/The_Silent_Handshake/writeup.md`
- Commit: `a5bcd4851cd6ec9cf7ba505d371c786f09d6c92c`
- URL: https://github.com/hax1ng/Incognito-7.0-Writeups/blob/a5bcd4851cd6ec9cf7ba505d371c786f09d6c92c/forensics/The_Silent_Handshake/writeup.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
