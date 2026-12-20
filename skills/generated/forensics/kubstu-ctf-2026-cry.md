---
id: kubstu-ctf-2026-cry
name: KubSTU CTF 2026 — Cry
description: During an incident at `xxx.xxx.lab`, the attacker allegedly exploited "some CVE." The response team was left with a network dump and heap memory fragments, and the goal is to reconstruct the chain of compromise and extract the flag.
category: forensics
triggers: [cry, challenge, initial analysis, core idea, walkthrough, key takeaways, kubstu, ctf]
tools: [tshark]
artifacts: [.rar, .pcap, .txt]
requires: [attachment]
auto: false
trusted: false
priority: 50
network: false
validation: imported
source_playbook: forensics-tech-cry-ffd36d38
source_type: technique
version: 1.0.0
level: technique
depends_on: [forensics-category-overview]
references: [skill:forensics-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# KubSTU CTF 2026 — Cry

> Converted from a technique playbook. **Draft:** review the commands and
> replace challenge-specific values before setting `auto: true` and
> `trusted: true`.

**Source:** `forensics-tech-cry-ffd36d38.json` (`TECH-1485D14EDF1FB7AD`)
**Source validation:** `imported`

## When to use

- Cry
- Challenge
- Initial Analysis
- Core Idea
- Walkthrough
- Key Takeaways

## Steps

### 1. Challenge

During an incident at `xxx.xxx.lab`, the attacker allegedly exploited "some CVE." The response team was left with a network dump and heap memory fragments, and the goal is to reconstruct the chain of compromise and extract the flag.

**Expected:** Produce the intermediate result or answer described here.

### 2. Initial Analysis

The attachment unpacks (`unrar x artifacts.rar`) into a folder containing `incident.pcap`, `server.crt`, `memory_manifest.txt`, and a pile of `memory_*.bin` / `memory_decoy_*.bin` files. The naming screams "go dig through raw memory for secrets" — but the manifest itself says the useful disclosure actually lives *inside* the PCAP's Heartbleed responses, and the loose `memory_*.bin` files are decoys. That's the first real lesson of this challenge: don't trust the obvious bait, read what the evidence tells you to do. Opening the PCAP in `tshark` shows a TLS conversation between `10.23.7.44:49152` and `10.23.7.10:443`, but frames are intentionally shuffled out of capture order — so straightforward "follow TCP stream" in a GUI tool won't line things up correctly. Reassembly has to use raw TCP sequence numbers (`tcp.seq_raw`) rather than capture order.

**Expected:** Produce the intermediate result or answer described here.

### 3. Core Idea

This challenge is a hands-on forensic reconstruction of **CVE-2014-0160, aka Heartbleed** — the infamous OpenSSL bug where a malformed TLS Heartbeat request could trick a server into echoing back up to 64 KB of adjacent heap memory, including private key material and other secrets. Here, the server's Heartbeat *responses* in the capture claim lengths far larger than the legitimate request data, which is the textbook fingerprint of an actual Heartbleed exploitation. Reassembling those oversized responses recovers planted fragments of the server's RSA private key — directly mirroring how real-world Heartbleed exploitation let attackers recover TLS private keys and retroactively decrypt captured sessions.

**Expected:** Produce the intermediate result or answer described here.

### 4. Walkthrough

1. **Reassemble both TCP directions by raw sequence number** (not capture order) for the `:443` conversation, producing an 809-byte client stream and a 4,263-byte server stream. 2. **Find the Heartbleed leaks.** The server stream contains three TLS Heartbeat response records (type `24`). After stripping the recognizable `PADDING` filler, each one contains structured entries of the form: Two entries (6 and 12) straddle a heartbeat-response boundary, so the parser has to carry incomplete entries forward into the next response instead of parsing each response in isolation. 3. **Recover the RSA private key via a known-plaintext XOR crib.** The first leaked fragment should start with the standard PEM header `-----BEGIN RSA PRIVATE KEY-----`. XORing that known plaintext against the ciphertext reveals a repeating keystream — `heartbeat-heap-2014` — which resets for every `LEAK` fragment. Decrypting all 18 fragments and stitching them together by their 43-byte (26 on the last pair) overlaps re

```python
"LEAK" || index:u16be || length:u16be || encrypted_fragment
```

**Expected:** Produce the intermediate result or answer described here.

### 5. Key Takeaways

- Heartbleed (CVE-2014-0160) is best understood by actually reconstructing a leak: oversized Heartbeat *response* lengths relative to the request are the giveaway, and leaked memory can hand over exactly the kind of secret (a private key) that unravels a whole TLS session. - When a PCAP's frames are out of order, reassemble by raw TCP sequence number (`tcp.seq_raw`), not by capture/display order. - A known-plaintext crib (a PEM header, a ZIP local-file-header) against ciphertext is a reliable way to recover a repeating XOR key without any brute force. - Follow the data where it leads: decrypting TLS was only the midpoint — the real flag lived in a file referenced by the decrypted HTTP response and delivered over a completely different protocol (SMB) in the same capture.

**Expected:** Produce the intermediate result or answer described here.

## Placeholders to review

`LEAK`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
